from uuid import UUID
from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.entities import Apple
from src.domain.interfaces import IAppleRepository


class AppleRepository(IAppleRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, apple: Apple) -> Apple:
        self.session.add(apple)
        await self.session.flush()
        await self.session.refresh(apple)
        return apple

    async def create_many(self, apples: list[Apple]) -> list[Apple]:
        self.session.add_all(apples)
        await self.session.flush()
        for apple in apples:
            await self.session.refresh(apple)
        return apples

    async def get_by_id(self, apple_id: UUID) -> Optional[Apple]:
        stmt = select(Apple).where(Apple.id == apple_id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def update(self, apple: Apple) -> Apple:
        await self.session.flush()
        await self.session.refresh(apple)
        return apple

    async def get_by_tree_id(self, tree_id: UUID) -> list[Apple]:
        stmt = select(Apple).where(Apple.tree_id == tree_id)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())
