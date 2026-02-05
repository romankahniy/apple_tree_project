from uuid import UUID
from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.domain.entities import Tree
from src.domain.interfaces import ITreeRepository


class TreeRepository(ITreeRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, tree: Tree) -> Tree:
        self.session.add(tree)
        await self.session.flush()
        await self.session.refresh(tree)
        return tree

    async def get_by_id(self, tree_id: UUID) -> Optional[Tree]:
        stmt = (
            select(Tree).where(Tree.id == tree_id).options(selectinload(Tree.apples))
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
