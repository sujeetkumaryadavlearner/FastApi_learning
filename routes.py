from fastapi import APIRouter, Depends
from database import get_db
from models import User, Order
from pydantic import BaseModel
import uuid

router = APIRouter(prefix="/api")


# ----------------------
# User Schemas
# ----------------------
class UserCreate(BaseModel):
    name: str
    grade: str


class UserResponse(BaseModel):
    id: uuid.UUID
    name: str
    grade: str

    class Config:
        from_attributes = True


# ----------------------
# Order Schemas
# ----------------------
class OrderCreate(BaseModel):
    user_id: uuid.UUID


class OrderResponse(BaseModel):
    order_id: uuid.UUID
    user_id: uuid.UUID

    class Config:
        from_attributes = True


# ----------------------
# Routes
# ----------------------
@router.post("/users", response_model=UserResponse)
def create_user(user: UserCreate, db=Depends(get_db)):
    db_user = User(name=user.name, grade=user.grade)

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


@router.post("/orders", response_model=OrderResponse)
def create_order(order: OrderCreate, db=Depends(get_db)):
    db_order = Order(user_id=order.user_id)

    db.add(db_order)
    db.commit()
    db.refresh(db_order)

    return db_order
