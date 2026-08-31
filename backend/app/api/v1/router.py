from fastapi import APIRouter
from app.api.v1.endpoints import auth, users, items

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(items.router, prefix="/items", tags=["Items & Tasks"])


@api_router.get("/health", tags=["Health Check"])
def health_check():
    return {"status": "ok", "message": "Backend service is operational"}