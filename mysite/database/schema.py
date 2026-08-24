from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import StatusChoices
from datetime import date


class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    age: Optional[int]
    phone_number: Optional[str]


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    age: Optional[int]
    phone_number: Optional[str]
    status: StatusChoices
    date_registered: date


class UserLoginShema(BaseModel):
    username: str
    password: str