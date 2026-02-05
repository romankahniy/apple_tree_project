from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends

from src.infrastructure.database.connection import get_session
from src.infrastructure.repositories import TreeRepository, AppleRepository
from src.application.services import TreeService, AppleService


async def get_tree_service(session: AsyncSession = Depends(get_session)) -> TreeService:
    tree_repo = TreeRepository(session)
    apple_repo = AppleRepository(session)
    return TreeService(tree_repo, apple_repo)


async def get_apple_service(session: AsyncSession = Depends(get_session)) -> AppleService:
    apple_repo = AppleRepository(session)
    tree_repo = TreeRepository(session)
    return AppleService(apple_repo, tree_repo)
