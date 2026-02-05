import logging

from fastapi import HTTPException, status

from app.repositories.user import UserRepository
from app.schemas.user import UserCreate, UserUpdate

logger = logging.getLogger(__name__)


class UserService:
    """Service for User business logic."""
    
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo
    
    async def create_user(self, user_data: UserCreate):
        """Create a new user with email uniqueness validation."""
        logger.info(f"Attempting to create user with email: {user_data.email}")
        
        # Check if email already exists
        existing_user = await self.user_repo.get_by_email(user_data.email)
        if existing_user:
            logger.warning(f"User creation failed - email already exists: {user_data.email}")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"User with email {user_data.email} already exists"
            )
        
        user = await self.user_repo.create(user_data)
        logger.info(f"User created successfully with id: {user.id}, email: {user.email}")
        return user
    
    async def get_user(self, user_id: int):
        """Get user by ID."""
        logger.debug(f"Fetching user with id: {user_id}")
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            logger.warning(f"User not found with id: {user_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {user_id} not found"
            )
        logger.debug(f"User found: {user.email}")
        return user
    
    async def get_all_users(self):
        """Get all users."""
        logger.debug("Fetching all users")
        users = await self.user_repo.get_all()
        logger.info(f"Retrieved {len(users)} users")
        return users
    
    async def update_user(self, user_id: int, user_data: UserUpdate):
        """Update user."""
        logger.info(f"Attempting to update user with id: {user_id}")
        
        # Check if email is being updated and if it already exists
        if user_data.email:
            existing_user = await self.user_repo.get_by_email(user_data.email)
            if existing_user and existing_user.id != user_id:
                logger.warning(f"User update failed - email already exists: {user_data.email}")
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"User with email {user_data.email} already exists"
                )
        
        user = await self.user_repo.update(user_id, user_data)
        if not user:
            logger.warning(f"User update failed - user not found with id: {user_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {user_id} not found"
            )
        logger.info(f"User updated successfully with id: {user_id}")
        return user
    
    async def delete_user(self, user_id: int):
        """Delete user."""
        logger.info(f"Attempting to delete user with id: {user_id}")
        deleted = await self.user_repo.delete(user_id)
        if not deleted:
            logger.warning(f"User deletion failed - user not found with id: {user_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {user_id} not found"
            )
        logger.info(f"User deleted successfully with id: {user_id}")
        return {"message": "User deleted successfully"}

