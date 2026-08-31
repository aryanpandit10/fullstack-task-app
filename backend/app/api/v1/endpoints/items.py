import csv
import io
from fastapi import APIRouter, Depends, HTTPException, status, Query
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from typing import Optional, List

from app.core.database import get_db
from app.models.user import User
from app.models.item import Item
from app.schemas.item import ItemCreate, ItemUpdate, ItemResponse, PaginatedItemResponse
from app.api.deps import get_current_user

router = APIRouter()


@router.post("/", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def create_task(
    task_in: ItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    task = Item(
        title=task_in.title,
        description=task_in.description,
        status=task_in.status,
        priority=task_in.priority,
        category=task_in.category,
        owner_id=current_user.id,
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


@router.get("/", response_model=PaginatedItemResponse)
def get_tasks(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    search: Optional[str] = None,
    status_filter: Optional[str] = Query(None, alias="status"),
    priority_filter: Optional[str] = Query(None, alias="priority"),
):
    query = db.query(Item).filter(Item.owner_id == current_user.id)

    if search:
        query = query.filter(Item.title.ilike(f"%{search}%"))
    if status_filter and status_filter != "all":
        query = query.filter(Item.status == status_filter)
    if priority_filter and priority_filter != "all":
        query = query.filter(Item.priority == priority_filter)

    total = query.count()
    items = query.order_by(Item.created_at.desc()).offset((page - 1) * limit).limit(limit).all()

    return {
        "total": total,
        "page": page,
        "limit": limit,
        "items": items,
    }


@router.get("/analytics/stats")
def get_task_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    user_tasks = db.query(Item).filter(Item.owner_id == current_user.id)
    total_tasks = user_tasks.count()

    completed = user_tasks.filter(Item.status == "completed").count()
    in_progress = user_tasks.filter(Item.status == "in_progress").count()
    todo = user_tasks.filter(Item.status == "todo").count()

    high_priority = user_tasks.filter(Item.priority == "high").count()
    medium_priority = user_tasks.filter(Item.priority == "medium").count()
    low_priority = user_tasks.filter(Item.priority == "low").count()

    completion_rate = round((completed / total_tasks * 100), 1) if total_tasks > 0 else 0

    return {
        "total": total_tasks,
        "completed": completed,
        "in_progress": in_progress,
        "todo": todo,
        "completion_rate": completion_rate,
        "priority_breakdown": {
            "high": high_priority,
            "medium": medium_priority,
            "low": low_priority,
        },
    }


@router.get("/export/csv")
def export_tasks_csv(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    tasks = db.query(Item).filter(Item.owner_id == current_user.id).all()

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["ID", "Title", "Description", "Status", "Priority", "Category", "Created At"])

    for t in tasks:
        writer.writerow([
            t.id,
            t.title,
            t.description or "",
            t.status,
            t.priority,
            t.category or "",
            t.created_at.strftime("%Y-%m-%d %H:%M:%S") if t.created_at else "",
        ])

    output.seek(0)
    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=my_tasks.csv"},
    )


@router.get("/{task_id}", response_model=ItemResponse)
def get_task_by_id(
    task_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    task = db.query(Item).filter(Item.id == task_id, Item.owner_id == current_user.id).first()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task


@router.put("/{task_id}", response_model=ItemResponse)
def update_task(
    task_id: str,
    task_in: ItemUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    task = db.query(Item).filter(Item.id == task_id, Item.owner_id == current_user.id).first()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")

    update_data = task_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    task = db.query(Item).filter(Item.id == task_id, Item.owner_id == current_user.id).first()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")

    db.delete(task)
    db.commit()
    return None