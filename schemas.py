from pydantic import BaseModel
from datetime import datetime

class UserCreate(BaseModel):
    username: str
    password: str

class UserOut(BaseModel):
    id: int
    username: str
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TaskBase(BaseModel):
    title: str
    completed: bool = False

class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    deadline: datetime | None = None
    is_done: bool = False

class TaskOut(BaseModel):
    id: int
    title: str
    description: str | None = None
    deadline: datetime | None = None
    is_done: bool
    owner_id: int

    class Config:
        from_attributes = True