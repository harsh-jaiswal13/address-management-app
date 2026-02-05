from datetime import datetime
from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    """Schema for creating a user."""
    name: str
    email: EmailStr


class UserUpdate(BaseModel):
    """Schema for updating a user."""
    name: str | None = None
    email: EmailStr | None = None


class UserResponse(BaseModel):
    """Schema for user response."""
    id: int
    name: str
    email: str
    created_at: datetime
    
    class Config:
        from_attributes = True
