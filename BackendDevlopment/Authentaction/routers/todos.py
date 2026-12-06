from typing import Annotated
from fastapi import APIRouter, Depends, status, HTTPException, Path
from database import get_db
from sqlalchemy.orm import Session
from schemas import CreateTodoRequest, CreateTodoResponse
from models import Todo
from routers.auth import get_current_user

router = APIRouter(
    prefix="/todos",
    tags=["todos"]
)

db_dependency = Annotated[Session, Depends(get_db)]
user_dependencies = Annotated[dict,Depends(get_current_user)]


@router.get("/")
def display_todo(
    user: user_dependencies,
    db: db_dependency
):
    return db.query(Todo).filter(
        Todo.owner_id == user["id"]
    ).all()

@router.post(
    "/",
    response_model=CreateTodoResponse,
    status_code=status.HTTP_201_CREATED
)
def create_todo(
    user: user_dependencies,
    todo: CreateTodoRequest,
    db: db_dependency,
):
    todo_model = Todo(
        **todo.model_dump(),
        owner_id=user["id"]
    )

    db.add(todo_model)
    db.commit()
    db.refresh(todo_model)

    return todo_model


@router.get("/{id}")
def get_todo_id(user: user_dependencies,db: db_dependency,id: int = Path(gt=0)):
    data = db.query(Todo).filter(
        Todo.owner_id == user["id"],
        Todo.id == id
    ).first()

    if data is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    return data


@router.put('/update_todo/{id}')
async def update_todo(user:user_dependencies,db:db_dependency,todo_req:CreateTodoRequest,id:int=Path(gt=0)):
    todo_model = db.query(Todo).filter(
        Todo.owner_id == user["id"],
        Todo.id == id
    ).first()
    if todo_model is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    todo_model.title = todo_req.title
    todo_model.description = todo_req.description
    todo_model.priority = todo_req.priority
    todo_model.completed = todo_req.completed

    db.commit()
    db.refresh(todo_model)
    return todo_model


@router.delete("/delete_todo/{id}")
def delete_todo(
    user: user_dependencies,
    db: db_dependency,
    id: int = Path(gt=0)
):
    todo_model = db.query(Todo).filter(
        Todo.owner_id == user["id"],
        Todo.id == id
    ).first()

    if todo_model is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    db.delete(todo_model)
    db.commit()

    return {
        "message": "Todo deleted successfully",
        "id": id
    }
