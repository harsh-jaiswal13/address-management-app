import logging

from fastapi import HTTPException, status

from app.repositories.address import AddressRepository
from app.repositories.user import UserRepository
from app.schemas.address import AddressCreate, AddressUpdate

logger = logging.getLogger(__name__)


class AddressService:
    """Service for Address business logic."""
    
    def __init__(self, address_repo: AddressRepository, user_repo: UserRepository):
        self.address_repo = address_repo
        self.user_repo = user_repo
    
    async def create_address(self, address_data: AddressCreate):
        """Create a new address with user validation."""
        logger.info(f"Attempting to create address for user_id: {address_data.user_id}")
        
        # Validate user exists
        user = await self.user_repo.get_by_id(address_data.user_id)
        if not user:
            logger.warning(f"Address creation failed - user not found: {address_data.user_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {address_data.user_id} not found"
            )
        
        address = await self.address_repo.create(address_data)
        logger.info(f"Address created successfully with id: {address.id} for user_id: {address_data.user_id}")
        return address
    
    async def get_address(self, address_id: int):
        """Get address by ID."""
        logger.debug(f"Fetching address with id: {address_id}")
        address = await self.address_repo.get_by_id(address_id)
        if not address:
            logger.warning(f"Address not found with id: {address_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Address with id {address_id} not found"
            )
        logger.debug(f"Address found: {address_id}")
        return address
    
    async def get_addresses_by_user(self, user_id: int):
        """Get all addresses for a user."""
        logger.debug(f"Fetching addresses for user_id: {user_id}")
        
        # Validate user exists
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            logger.warning(f"Cannot fetch addresses - user not found: {user_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {user_id} not found"
            )
        
        addresses = await self.address_repo.get_by_user_id(user_id)
        logger.info(f"Retrieved {len(addresses)} addresses for user_id: {user_id}")
        return addresses
    
    async def get_all_addresses(self):
        """Get all addresses."""
        logger.debug("Fetching all addresses")
        addresses = await self.address_repo.get_all()
        logger.info(f"Retrieved {len(addresses)} addresses")
        return addresses
    
    async def update_address(self, address_id: int, address_data: AddressUpdate):
        """Update address."""
        logger.info(f"Attempting to update address with id: {address_id}")
        address = await self.address_repo.update(address_id, address_data)
        if not address:
            logger.warning(f"Address update failed - address not found with id: {address_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Address with id {address_id} not found"
            )
        logger.info(f"Address updated successfully with id: {address_id}")
        return address
    
    async def delete_address(self, address_id: int):
        """Delete address."""
        logger.info(f"Attempting to delete address with id: {address_id}")
        deleted = await self.address_repo.delete(address_id)
        if not deleted:
            logger.warning(f"Address deletion failed - address not found with id: {address_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Address with id {address_id} not found"
            )
        logger.info(f"Address deleted successfully with id: {address_id}")
        return {"message": "Address deleted successfully"}
    
    async def search_addresses_by_distance(self, user_id:int,lat: float, lon: float, distance_km: float):
        """Find addresses within a given distance from coordinates."""
        logger.info(f"Searching addresses within {distance_km}km of coordinates ({lat}, {lon}) for user_id: {user_id}")
        
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            logger.warning(f"Distance search failed - user not found: {user_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {user_id} not found"
            )
        
        addresses = await self.address_repo.find_within_distance(lat, lon, distance_km, user_id)
        logger.info(f"Found {len(addresses)} addresses within {distance_km}km for user_id: {user_id}")
        return addresses

