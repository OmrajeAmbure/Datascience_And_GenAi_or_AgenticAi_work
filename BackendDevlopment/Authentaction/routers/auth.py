from fastapi import APIRouter,status,Depends
from schemas import CreateUserRequest
from models import User
from datetime import datetime, timedelta
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer


from database import SessionLocal, engine, Base, get_db

from jose import jwt

router = APIRouter(
    prefix="/users",
    tags=["users"]
)



# Replace this with your actual secret key
SECRET_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9"
ALGORITHM = "HS256"

bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth_bearer = OAuth2PasswordBearer(tokenUrl="users/token")

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_user(
    create_user_request: CreateUserRequest,
    db=Depends(get_db)
):
    create_user_model = User(
        username=create_user_request.username,
        email=create_user_request.email,
        first_name=create_user_request.first_name,
        last_name=create_user_request.last_name,
        role=create_user_request.role,
        hashed_password=bcrypt_context.hash(create_user_request.password),
        is_active=True
    )

    db.add(create_user_model)
    db.commit()
    db.refresh(create_user_model)
    return create_user_model

@router.post("/login")  
async def get_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db=Depends(get_db)
):
    user = db.query(User).filter(User.username == form_data.username).first()
    if not user:
        return {"error": "Invalid username or password"}
    
    if not bcrypt_context.verify(form_data.password, user.hashed_password):
        return {"error": "Invalid username or password"}
    
    # Here you would generate and return a token (e.g., JWT) for the authenticated user
    encode = {'sub': user.username,'id': user.id, 'role': user.role}
    expires = datetime.now() + timedelta(minutes=30)  # Token expiration time
    encode.update({"exp": expires})

    token = jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)
    return {"message": "Login successful", "user_id": user.id, "token": token,'type':'bearer'}

