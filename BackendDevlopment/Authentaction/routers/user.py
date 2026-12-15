
from typing import Annotated
from fastapi import APIRouter, Depends, status, HTTPException
from models import User
from schemas import UserResponse, UserVerification
from database import get_db
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from routers.auth import get_current_user

bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

router = APIRouter(
    prefix="/users",
    tags=["users"]
)

db_dependency = Annotated[Session, Depends(get_db)]
user_dependencies = Annotated[dict, Depends(get_current_user)]


@router.get("/", status_code=status.HTTP_200_OK,response_model=UserResponse)
async def get_user(
    user: user_dependencies,
    db: db_dependency
):
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication Failed"
        )

    return db.query(User).filter(
        User.id == user.get("id")
    ).first()

@router.put('/password',status_code=status.HTTP_204_NO_CONTENT)
async def change_password(user:user_dependencies,db: db_dependency,user_vereficartion:UserVerification):
    if user is None:
        raise HTTPException(status_code=401,detail="Authentaction Failed")
    user_model = db.query(User).filter(User.id == user.get('id')).first()
    if not bcrypt_context.verify(user_vereficartion.password,user_model.hashed_password):
        raise HTTPException(status_code=401,detail="Error Matching Password")
    user_model.hashed_password = bcrypt_context.hash(user_vereficartion.new_password)
    db.add(user_model)
    db.commit()
    