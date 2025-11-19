from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from services import auth_service
from database import SessionLocal

router = APIRouter()

@router.post("/login")
async def login(email: str, password: str):
    # Authentication logic
    pass