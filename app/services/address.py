from fastapi import HTTPException, status

from app.repositories.address import AddressRepository
from app.repositories.user import UserRepository
from app.schemas.address import AddressCreate, AddressUpdate


class AddressService:
    """Service for Address business logic."""
    
    def __init__(self, address_repo: AddressRepository, user_repo: UserRepository):
        self.address_repo = address_repo
        self.user_repo = user_repo
    
    async def create_address(self, address_data: AddressCreate):
        """Create a new address with user validation."""
        # Validate user exists
        user = await self.user_repo.get_by_id(address_data.user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {address_data.user_id} not found"
            )
        
        return await self.address_repo.create(address_data)
    
    async def get_address(self, address_id: int):
        """Get address by ID."""
        address = await self.address_repo.get_by_id(address_id)
        if not address:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Address with id {address_id} not found"
            )
        return address
    
    async def get_addresses_by_user(self, user_id: int):
        """Get all addresses for a user."""
        # Validate user exists
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {user_id} not found"
            )
        
        return await self.address_repo.get_by_user_id(user_id)
    
    async def get_all_addresses(self):
        """Get all addresses."""
        return await self.address_repo.get_all()
    
    async def update_address(self, address_id: int, address_data: AddressUpdate):
        """Update address."""
        address = await self.address_repo.update(address_id, address_data)
        if not address:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Address with id {address_id} not found"
            )
        return address
    
    async def delete_address(self, address_id: int):
        """Delete address."""
        deleted = await self.address_repo.delete(address_id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Address with id {address_id} not found"
            )
        return {"message": "Address deleted successfully"}
    
    async def search_addresses_by_distance(self, user_id:int,lat: float, lon: float, distance_km: float):
        """Find addresses within a given distance from coordinates."""
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {user_id} not found"
            )
        return await self.address_repo.find_within_distance(lat, lon, distance_km,user_id)
