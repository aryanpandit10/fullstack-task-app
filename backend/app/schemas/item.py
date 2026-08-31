from pydantic import BaseModel, ConfigDict
from typing import Optional, List
from datetime import datetime


class ItemBase(BaseModel):
    title: str
    description: Optional[str] = None
    status: str = "todo"
    priority: str = "medium"
    category: Optional[str] = "General"


class ItemCreate(ItemBase):
    pass


class ItemUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    category: Optional[str] = None


class ItemResponse(ItemBase):
    id: str
    owner_id: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class PaginatedItemResponse(BaseModel):
    total: int
    page: int
    limit: int
    items: List[ItemResponse]