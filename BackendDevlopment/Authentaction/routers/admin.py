
from typing import Annotated
from fastapi import APIRouter, Depends, status, HTTPException, Path
from database import get_db
from sqlalchemy.orm import Session
from models import Todo
from routers.auth import get_current_user

router = APIRouter(
    prefix="/admin",
    tags=["admin"]
)

db_dependency = Annotated[Session, Depends(get_db)]
user_dependencies = Annotated[dict, Depends(get_current_user)]


@router.get("/todo", status_code=status.HTTP_200_OK)
async def read_all(
    user: user_dependencies,
    db: db_dependency
):
    if user.get("role") != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not authorized to access this resource"
        )
    return db.query(Todo).all()


@router.delete(
    "/delete_todo/{id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_todo(
    user: user_dependencies,
    db: db_dependency,
    id: int = Path(gt=0)
):
    # Check admin permission
    if user.get("role") != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not authorized to access this resource"
        )

    # Find Todo
    todo_model = db.query(Todo).filter(
        Todo.id == id
    ).first()

    # Check Todo exists
    if todo_model is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    # Delete Todo
    db.delete(todo_model)
    db.commit()
    return None
