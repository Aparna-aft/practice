from fastapi import FastAPI
from routers import auth

app = FastAPI(
    title="Admin Vendor API",
    version="1.0.0"
)

app.include_router(
    auth.router,
    prefix="/auth",
    tags=["Auth"]
)