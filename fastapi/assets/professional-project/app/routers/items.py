from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.database import get_db
from app.services import item_service
from app.models.item import ItemCreate, ItemRead
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter()

@router.get("/items/", response_model=list[ItemRead])
def read_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    items = item_service.get_items(db, skip=skip, limit=limit)
    return items

@router.post("/items/", response_model=ItemRead)
def create_item(item: ItemCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return item_service.create_item(db=db, item=item)
