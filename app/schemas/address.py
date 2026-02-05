from datetime import datetime
from pydantic import BaseModel, Field, field_validator


class AddressCreate(BaseModel):
    """Schema for creating an address."""
    user_id: int
    street: str
    city: str
    state: str
    zip_code: str
    country: str
    latitude: float = Field(..., ge=-90, le=90, description="Latitude must be between -90 and 90")
    longitude: float = Field(..., ge=-180, le=180, description="Longitude must be between -180 and 180")


class AddressUpdate(BaseModel):
    """Schema for updating an address."""
    street: str | None = None
    city: str | None = None
    state: str | None = None
    zip_code: str | None = None
    country: str | None = None
    latitude: float | None = Field(None, ge=-90, le=90, description="Latitude must be between -90 and 90")
    longitude: float | None = Field(None, ge=-180, le=180, description="Longitude must be between -180 and 180")


class AddressResponse(BaseModel):
    """Schema for address response."""
    id: int
    user_id: int
    street: str
    city: str
    state: str
    zip_code: str
    country: str
    latitude: float
    longitude: float
    created_at: datetime
    
    class Config:
        from_attributes = True


class AddressSearchQuery(BaseModel):
    """Schema for searching addresses within distance."""
    latitude: float = Field(..., ge=-90, le=90, description="Latitude must be between -90 and 90")
    longitude: float = Field(..., ge=-180, le=180, description="Longitude must be between -180 and 180")
    distance_km: float = Field(..., gt=0, description="Distance in kilometers must be greater than 0")
