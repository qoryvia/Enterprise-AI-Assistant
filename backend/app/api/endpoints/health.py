from fastapi import APIRouter

router = APIRouter()


@router.get("")
async def health_check():
    return {
        "status": "healthy",
        "message": "Enterprise AI Assistant backend is running"
    }