import pytest
from unittest.mock import AsyncMock
from uuid import uuid4

from src.domain.entities import Tree, Apple
from src.domain.value_objects import AppleColor
from src.application.services import TreeService, AppleService


@pytest.mark.asyncio
async def test_plant_tree():
    tree_repo = AsyncMock()
    apple_repo = AsyncMock()

    tree = Tree.create()
    tree_repo.create.return_value = tree
    apple_repo.create_many.return_value = []

    service = TreeService(tree_repo, apple_repo)

    await service.plant_tree()

    assert tree_repo.create.called
    assert apple_repo.create_many.called

    apples_arg = apple_repo.create_many.call_args[0][0]
    assert 3 <= len(apples_arg) <= 10

    colors = [a.color for a in apples_arg]
    assert AppleColor.RED in colors
    assert AppleColor.GREEN in colors


@pytest.mark.asyncio
async def test_get_tree():
    tree_repo = AsyncMock()
    apple_repo = AsyncMock()

    tree_id = uuid4()
    tree = Tree.create()
    tree.id = tree_id
    tree_repo.get_by_id.return_value = tree

    service = TreeService(tree_repo, apple_repo)
    result = await service.get_tree(tree_id)

    assert result == tree
    tree_repo.get_by_id.assert_called_once_with(tree_id)


@pytest.mark.asyncio
async def test_pick_apple_success():
    apple_repo = AsyncMock()
    tree_repo = AsyncMock()

    tree = Tree.create()
    apple1 = Apple.create(tree_id=tree.id, color=AppleColor.RED)
    apple2 = Apple.create(tree_id=tree.id, color=AppleColor.RED)
    apple3 = Apple.create(tree_id=tree.id, color=AppleColor.GREEN)
    apple4 = Apple.create(tree_id=tree.id, color=AppleColor.GREEN)
    tree.apples = [apple1, apple2, apple3, apple4]

    apple_repo.get_by_id.return_value = apple1
    tree_repo.get_by_id.return_value = tree
    apple_repo.update.return_value = apple1

    service = AppleService(apple_repo, tree_repo)
    result = await service.pick_apple(apple1.id)

    assert result.is_picked is True
    apple_repo.update.assert_called_once()


@pytest.mark.asyncio
async def test_pick_apple_not_found():
    apple_repo = AsyncMock()
    tree_repo = AsyncMock()

    apple_repo.get_by_id.return_value = None

    service = AppleService(apple_repo, tree_repo)

    with pytest.raises(ValueError, match="Apple not found"):
        await service.pick_apple(uuid4())
