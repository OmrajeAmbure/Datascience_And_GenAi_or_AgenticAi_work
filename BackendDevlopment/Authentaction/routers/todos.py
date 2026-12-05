from fastapi import APIRouter
from schemas import CreateTodoRequest, CreateTodoResponse
from models import Todo

todos = [] 

router = APIRouter(
    prefix="/todos",
    tags=["todos"]
)

@router.get('/')
async def display_todo():
    return {"task":todos};

# 1. CreateTodoResponse goes in `response_model` (Output)
@router.post("/", response_model=CreateTodoResponse)
def create_todo(todo: CreateTodoRequest):  # 2. CreateTodoRequest goes as the parameter type (Input)
    print(todo)
    # Simulate saving to a database (which generates an `id` and converts `completed` to a bool)
    new_todo = {
        "id": len(todos)+1,
        "title": todo.title,
        "description": todo.description,
        "completed": bool(todo.completed)
    }
    todos.append(new_todo)
    # FastAPI uses CreateTodoResponse to validate and filter this return dictionary
    return new_todo
