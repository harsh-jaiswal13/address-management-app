from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.repositories.address import AddressRepository
from app.repositories.user import UserRepository
from app.services.address import AddressService
from app.schemas.address import AddressCreate, AddressUpdate, AddressResponse

router = APIRouter(prefix="/addresses", tags=["Addresses"])


def get_address_service(db: AsyncSession = Depends(get_db)) -> AddressService:
    """Dependency to get address service."""
    address_repo = AddressRepository(db)
    user_repo = UserRepository(db)
    return AddressService(address_repo, user_repo)


@router.post("/", response_model=AddressResponse, status_code=status.HTTP_201_CREATED)
async def create_address(
    address_data: AddressCreate,
    service: AddressService = Depends(get_address_service)
):
    """Create a new address."""
    return await service.create_address(address_data)


@router.get("/", response_model=list[AddressResponse])
async def get_all_addresses(service: AddressService = Depends(get_address_service)):
    """Get all addresses."""
    return await service.get_all_addresses()


@router.get("/user/{user_id}/search", response_model=list[AddressResponse])
async def search_addresses(
    user_id: int,
    latitude: float = Query(..., ge=-90, le=90, description="Latitude"),
    longitude: float = Query(..., ge=-180, le=180, description="Longitude"),
    distance_km: float = Query(..., gt=0, description="Distance in kilometers"),
    service: AddressService = Depends(get_address_service)
):
    """Search addresses within a given distance from coordinates."""
    return await service.search_addresses_by_distance(user_id,latitude, longitude, distance_km)


@router.get("/user/{user_id}", response_model=list[AddressResponse])
async def get_user_addresses(
    user_id: int,
    service: AddressService = Depends(get_address_service)
):
    """Get all addresses for a specific user."""
    return await service.get_addresses_by_user(user_id)


@router.get("/{address_id}", response_model=AddressResponse)
async def get_address(
    address_id: int,
    service: AddressService = Depends(get_address_service)
):
    """Get address by ID."""
    return await service.get_address(address_id)


@router.put("/{address_id}", response_model=AddressResponse)
async def update_address(
    address_id: int,
    address_data: AddressUpdate,
    service: AddressService = Depends(get_address_service)
):
    """Update address."""
    return await service.update_address(address_id, address_data)


@router.delete("/{address_id}")
async def delete_address(
    address_id: int,
    service: AddressService = Depends(get_address_service)
):
    """Delete address."""
    return await service.delete_address(address_id)
