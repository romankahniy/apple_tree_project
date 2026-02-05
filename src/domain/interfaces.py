from abc import ABC, abstractmethod
from uuid import UUID
from typing import Optional

from src.domain.entities import Tree, Apple


class ITreeRepository(ABC):
    @abstractmethod
    async def create(self, tree: Tree) -> Tree:
        pass

    @abstractmethod
    async def get_by_id(self, tree_id: UUID) -> Optional[Tree]:
        pass


class IAppleRepository(ABC):
    @abstractmethod
    async def create(self, apple: Apple) -> Apple:
        pass

    @abstractmethod
    async def create_many(self, apples: list[Apple]) -> list[Apple]:
        pass

    @abstractmethod
    async def get_by_id(self, apple_id: UUID) -> Optional[Apple]:
        pass

    @abstractmethod
    async def update(self, apple: Apple) -> Apple:
        pass

    @abstractmethod
    async def get_by_tree_id(self, tree_id: UUID) -> list[Apple]:
        pass
