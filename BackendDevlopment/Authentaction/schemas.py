from pydantic import BaseModel

class CreateUserRequest(BaseModel):
    username: str
    email : str
    first_name: str
    last_name : str
    role : str
    password : str

class CreateUserResponse(BaseModel):
    id: int
    username: str
    email : str
    farist_name: str
    last_name : str

class CreateTodoRequest(BaseModel):
    title: str
    description: str
    priority: int
    completed: bool
    
class CreateTodoResponse(BaseModel):
    id: int
    title: str
    description: str
    priority: int
    completed: bool
    