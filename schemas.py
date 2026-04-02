from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    username: str
    is_active: bool

    class Config:
        from_attributes = True
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TicketCreate(BaseModel):
    title: str
    description: str
    status: str

class TicketUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    status: Optional[str]

class TicketResponse(BaseModel):
    id: int
    title: str
    description: str
    status: str
    owner_id: int

    class Config:
        from_attributes = True
        from_attributes = True

class ProyectoCreate(BaseModel):
    name: str
    description: str

class ProyectoUpdate(BaseModel):
    name: Optional[str]
    description: Optional[str]

class ProyectoResponse(BaseModel):
    id: int
    name: str
    description: str
    owner_id: int

    class Config:
        from_attributes = True
        from_attributes = True