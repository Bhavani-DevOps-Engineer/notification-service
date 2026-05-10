from fastapi import APIRouter, HTTPException

from src.services.notification_service import send_notification

router = APIRouter()


@router.post("/")
def notify(data: dict):

    user = data.get("user")
    message = data.get("message")

    if not user or not message:
        raise HTTPException(
            status_code=400,
            detail="Invalid request"
        )

    return send_notification(user, message)
