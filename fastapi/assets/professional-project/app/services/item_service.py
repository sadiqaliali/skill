from sqlmodel import Session, select
from app.models.item import Item, ItemCreate

def get_items(db: Session, skip: int = 0, limit: int = 100) -> list[Item]:
    statement = select(Item).offset(skip).limit(limit)
    return db.exec(statement).all()

def create_item(db: Session, item: ItemCreate) -> Item:
    db_item = Item.from_orm(item)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

