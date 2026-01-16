from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

class LoginRequest(BaseModel):
    username: str
    password: str

@router.post("/login")
def login(creds: LoginRequest):
    if creds.username == "user" and creds.password == "password":
        return {"token": "mock_jwt_token"}
    raise HTTPException(status_code=401, detail="Invalid credentials")
