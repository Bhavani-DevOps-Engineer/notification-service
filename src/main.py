from fastapi import FastAPI
from src.controllers.notification_controller import router

app = FastAPI()

app.include_router(router, prefix="/notifications")


@app.get("/health")
def health():
    return {"status": "Notification service running"}
