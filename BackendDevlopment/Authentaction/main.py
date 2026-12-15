from fastapi import FastAPI
from database import Base, engine
from models import User, Todo
from routers import auth
from routers import todos
from routers import admin
from routers import user

app = FastAPI()

# Create database tables
Base.metadata.create_all(bind=engine)

@app.get("/healthy")
async def demo():
    return {"Status":"Healthy"}

# Register routers
app.include_router(auth.router)
app.include_router(todos.router)
app.include_router(admin.router)
app.include_router(user.router)

