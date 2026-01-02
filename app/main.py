from fastapi import FastAPI, HTTPException
from app.models import create_user, get_user
from schemas.user_api import UserCreate, UserResponse

app = FastAPI(title="QA Api Profesional")

@app.post("/users", response_model=UserResponse, status_code=201)
def create_user_endpoint(user: UserCreate):
    user_id = create_user(user.name, user.email)

    return {
        "id": user_id,
        "email": user.email,
        "name": user.name
    }

@app.get("/users/{user_id}", response_model=UserResponse)
def get_user_endpoint(user_id: int):
    user = get_user(user_id)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user