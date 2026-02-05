import math
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.address import Address
from app.schemas.address import AddressCreate, AddressUpdate


class AddressRepository:
    """Repository for Address database operations."""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def create(self, address_data: AddressCreate) -> Address:
        """Create a new address."""
        address = Address(**address_data.model_dump())
        self.db.add(address)
        await self.db.commit()
        await self.db.refresh(address)
        return address
    
    async def get_by_id(self, address_id: int) -> Address | None:
        """Get address by ID."""
        result = await self.db.execute(select(Address).where(Address.id == address_id))
        return result.scalar_one_or_none()
    
    async def get_by_user_id(self, user_id: int) -> list[Address]:
        """Get all addresses for a user."""
        result = await self.db.execute(
            select(Address)
            .where(Address.user_id == user_id)
            .order_by(Address.created_at.desc())  # Most recent first
        )
        return list(result.scalars().all())
    
    async def get_all(self, limit: int = 1000, offset: int = 0) -> list[Address]:
        """Get all addresses with pagination."""
        result = await self.db.execute(
            select(Address)
            .limit(limit)
            .offset(offset)
            .order_by(Address.id)
        )
        return list(result.scalars().all())
    
    async def update(self, address_id: int, address_data: AddressUpdate) -> Address | None:
        """Update address."""
        address = await self.get_by_id(address_id)
        if not address:
            return None
        
        update_data = address_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(address, field, value)
        
        await self.db.commit()
        await self.db.refresh(address)
        return address
    
    async def delete(self, address_id: int) -> bool:
        """Delete address."""
        address = await self.get_by_id(address_id)
        if not address:
            return False
        
        await self.db.delete(address)
        await self.db.commit()
        return True
    
    async def find_within_distance(
        self, 
        lat: float, 
        lon: float, 
        distance_km: float,
        user_id: int | None = None
    ) -> list[Address]:
        """
        Find addresses within a given distance from coordinates.
        Uses bounding box pre-filter + Haversine for accuracy.
        """
        # Validate inputs
        if not (-90 <= lat <= 90):
            raise ValueError("Latitude must be between -90 and 90")
        if not (-180 <= lon <= 180):
            raise ValueError("Longitude must be between -180 and 180")
        if distance_km <= 0:
            raise ValueError("Distance must be positive")
        
        # Calculate bounding box to reduce dataset
        lat_delta = distance_km / 111.0
        
        # Handle edge case near poles   Very close to poles   Check all longitudes
        cos_lat = abs(math.cos(math.radians(lat)))
        if cos_lat < 0.0001: 
            lon_delta = 180.0 
        else:
            lon_delta = distance_km / (111.0 * cos_lat)
        
        # Build query with bounding box
        stmt = select(Address).where(
            Address.latitude >= lat - lat_delta,
            Address.latitude <= lat + lat_delta,
            Address.longitude >= lon - lon_delta,
            Address.longitude <= lon + lon_delta
        )
        
        if user_id is not None:
            stmt = stmt.where(Address.user_id == user_id)
        
        result = await self.db.execute(stmt)
        candidates = result.scalars().all()
        
        # Apply precise Haversine calculation
        nearby_addresses = [
            address for address in candidates
            if self._calculate_distance(lat, lon, address.latitude, address.longitude) <= distance_km
        ]
        
        return nearby_addresses
    
    @staticmethod
    def _calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """
        Calculate distance between two coordinates using Haversine formula.
        Returns distance in kilometers.
        """
        # Earth's radius in kilometers
        R = 6371          

        # Convert to radians
        lat1_rad = math.radians(lat1)
        lat2_rad = math.radians(lat2)
        delta_lat = math.radians(lat2 - lat1)
        delta_lon = math.radians(lon2 - lon1)
        
        # Haversine formula
        a = math.sin(delta_lat / 2) ** 2 + \
            math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(delta_lon / 2) ** 2
        c = 2 * math.asin(math.sqrt(a))
        
        return R * c