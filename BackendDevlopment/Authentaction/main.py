from fastapi import FastAPI
from database import Base, engine
from models import User, Todo
from routers import auth
from routers import todos

app = FastAPI()

# Create database tables
Base.metadata.create_all(bind=engine)

# Register routers
app.include_router(auth.router)
app.include_router(todos.router)

@app.get("/")
async def demo():
    return "Hello world"