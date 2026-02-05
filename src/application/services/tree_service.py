import random
from uuid import UUID
from typing import Optional

from src.domain.entities import Tree, Apple
from src.domain.value_objects import AppleColor
from src.domain.interfaces import ITreeRepository, IAppleRepository


class TreeService:
    def __init__(
        self, tree_repository: ITreeRepository, apple_repository: IAppleRepository
    ):
        self.tree_repository = tree_repository
        self.apple_repository = apple_repository

    async def plant_tree(self) -> Tree:
        tree = Tree.create()
        tree = await self.tree_repository.create(tree)

        apples_count = random.randint(3, 10)

        apples = []
        for _ in range(apples_count):
            color = random.choice([AppleColor.RED, AppleColor.GREEN])
            apple = Apple.create(tree_id=tree.id, color=color)
            apples.append(apple)

        red_count = sum(1 for a in apples if a.color == AppleColor.RED)
        green_count = sum(1 for a in apples if a.color == AppleColor.GREEN)

        if red_count == 0:
            apples[0].color = AppleColor.RED

        if green_count == 0:
            apples[-1].color = AppleColor.GREEN

        apples = await self.apple_repository.create_many(apples)
        tree.apples = apples

        return tree

    async def get_tree(self, tree_id: UUID) -> Optional[Tree]:
        return await self.tree_repository.get_by_id(tree_id)
