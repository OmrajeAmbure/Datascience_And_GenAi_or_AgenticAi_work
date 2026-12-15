from pydantic import BaseModel,Field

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
    first_name: str
    last_name : str

class UserVerification(BaseModel):
    password: str
    new_password: str = Field(min_length=6)

class CreateTodoRequest(BaseModel):
    title: str
    description: str
    priority: int
    completed: bool = False

class CreateTodoResponse(BaseModel):
    id: int
    title: str
    description: str
    priority: int
    completed: bool
    owner_id: int

from pydantic import BaseModel

class UserResponse(BaseModel):
    username: str
    email: str
    first_name: str
    last_name: str
    role: str
