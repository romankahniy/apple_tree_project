from uuid import UUID
from typing import Optional

from src.domain.entities import Apple
from src.domain.interfaces import IAppleRepository, ITreeRepository


class AppleService:
    def __init__(
        self, apple_repository: IAppleRepository, tree_repository: ITreeRepository
    ):
        self.apple_repository = apple_repository
        self.tree_repository = tree_repository

    async def pick_apple(self, apple_id: UUID) -> Apple:
        apple = await self.apple_repository.get_by_id(apple_id)
        if not apple:
            raise ValueError("Apple not found")

        tree = await self.tree_repository.get_by_id(apple.tree_id)
        if not tree:
            raise ValueError("Tree not found")

        tree.can_pick_apple(apple)
        apple.pick()
        apple = await self.apple_repository.update(apple)

        return apple

    async def get_apple(self, apple_id: UUID) -> Optional[Apple]:
        return await self.apple_repository.get_by_id(apple_id)
