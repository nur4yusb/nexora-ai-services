# app/api/v1/router.py
from fastapi import APIRouter
from app.api.v1.endpoints import documents

api_router = APIRouter()

# Doküman yükleme rotalarını dahil et
api_router.include_router(documents.router, prefix="/documents", tags=["Documents"])