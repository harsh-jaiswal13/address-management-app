import logging

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate

logger = logging.getLogger(__name__)


class UserRepository:
    """Repository for User database operations."""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def create(self, user_data: UserCreate) -> User:
        """Create a new user."""
        logger.debug(f"Creating user in database: {user_data.email}")
        user = User(**user_data.model_dump())
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        logger.debug(f"User created in database with id: {user.id}")
        return user
    
    async def get_by_id(self, user_id: int) -> User | None:
        """Get user by ID."""
        logger.debug(f"Querying user by id: {user_id}")
        result = await self.db.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()
    
    async def get_by_email(self, email: str) -> User | None:
        """Get user by email."""
        logger.debug(f"Querying user by email: {email}")
        result = await self.db.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()
    
    async def get_all(self) -> list[User]:
        """Get all users."""
        logger.debug("Querying all users from database")
        result = await self.db.execute(select(User))
        return list(result.scalars().all())
    
    async def update(self, user_id: int, user_data: UserUpdate) -> User | None:
        """Update user."""
        logger.debug(f"Updating user in database: {user_id}")
        user = await self.get_by_id(user_id)
        if not user:
            return None
        
        update_data = user_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(user, field, value)
        
        await self.db.commit()
        await self.db.refresh(user)
        logger.debug(f"User updated in database: {user_id}")
        return user
    
    async def delete(self, user_id: int) -> bool:
        """Delete user."""
        logger.debug(f"Deleting user from database: {user_id}")
        user = await self.get_by_id(user_id)
        if not user:
            return False
        
        await self.db.delete(user)
        await self.db.commit()
        logger.debug(f"User deleted from database: {user_id}")
        return True

