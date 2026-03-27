from pydantic import BaseModel, EmailStr
from typing import Optional

class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str
    phone: Optional[str] = None
    user_type: Optional[str] = None


class LoginModel(BaseModel):
    email: str
    password: str