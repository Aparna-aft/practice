from fastapi import FastAPI
from app.routers import auth, users

app = FastAPI(
    title="Admin Vendor API",
    version="1.0.0"
)

app.include_router(
    auth.router,
    prefix="/auth",
    tags=["Auth"]
)
app.include_router(users.router, prefix="/users", tags=["Users"])