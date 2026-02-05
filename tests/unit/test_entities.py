import pytest
from uuid import uuid4
from datetime import datetime

from src.domain.entities import Tree, Apple
from src.domain.value_objects import AppleColor
from src.domain.exceptions import (
    CannotPickLastRedAppleError,
    CannotPickGreenAppleError,
    AppleAlreadyPickedError,
    MustHaveAtLeastOneAppleError
)


def test_apple_create():
    tree_id = uuid4()
    apple = Apple.create(tree_id=tree_id, color=AppleColor.RED)

    assert apple.id is not None
    assert apple.tree_id == tree_id
    assert apple.color == AppleColor.RED
    assert apple.is_picked is False
    assert isinstance(apple.created_at, datetime)


def test_apple_pick():
    apple = Apple.create(tree_id=uuid4(), color=AppleColor.RED)

    assert apple.is_picked is False
    apple.pick()
    assert apple.is_picked is True


def test_cannot_pick_already_picked_apple():
    apple = Apple.create(tree_id=uuid4(), color=AppleColor.RED)
    apple.pick()

    with pytest.raises(AppleAlreadyPickedError) as exc_info:
        apple.pick()

    assert exc_info.value.code == "APPLE_ALREADY_PICKED"


def test_tree_create():
    tree = Tree.create()

    assert tree.id is not None
    assert isinstance(tree.created_at, datetime)
    assert tree.apples == []


def test_cannot_pick_last_red_apple():
    tree = Tree.create()
    red_apple = Apple.create(tree_id=tree.id, color=AppleColor.RED)
    green_apple1 = Apple.create(tree_id=tree.id, color=AppleColor.GREEN)
    green_apple2 = Apple.create(tree_id=tree.id, color=AppleColor.GREEN)
    tree.apples = [red_apple, green_apple1, green_apple2]

    with pytest.raises(CannotPickLastRedAppleError) as exc_info:
        tree.can_pick_apple(red_apple)

    assert exc_info.value.code == "CANNOT_PICK_LAST_RED_APPLE"


def test_cannot_pick_green_if_less_than_two():
    tree = Tree.create()
    red_apple1 = Apple.create(tree_id=tree.id, color=AppleColor.RED)
    red_apple2 = Apple.create(tree_id=tree.id, color=AppleColor.RED)
    green_apple = Apple.create(tree_id=tree.id, color=AppleColor.GREEN)
    tree.apples = [red_apple1, red_apple2, green_apple]

    with pytest.raises(CannotPickGreenAppleError) as exc_info:
        tree.can_pick_apple(green_apple)

    assert exc_info.value.code == "CANNOT_PICK_GREEN_APPLE"


def test_cannot_pick_if_only_one_apple_left():
    tree = Tree.create()
    apple1 = Apple.create(tree_id=tree.id, color=AppleColor.RED)
    apple2 = Apple.create(tree_id=tree.id, color=AppleColor.GREEN)
    tree.apples = [apple1, apple2]

    tree.can_pick_apple(apple1)
    apple1.pick()

    with pytest.raises(MustHaveAtLeastOneAppleError) as exc_info:
        tree.can_pick_apple(apple2)

    assert exc_info.value.code == "MUST_HAVE_AT_LEAST_ONE_APPLE"


def test_can_pick_valid_apple():
    tree = Tree.create()
    red_apple1 = Apple.create(tree_id=tree.id, color=AppleColor.RED)
    red_apple2 = Apple.create(tree_id=tree.id, color=AppleColor.RED)
    green_apple1 = Apple.create(tree_id=tree.id, color=AppleColor.GREEN)
    green_apple2 = Apple.create(tree_id=tree.id, color=AppleColor.GREEN)
    tree.apples = [red_apple1, red_apple2, green_apple1, green_apple2]

    tree.can_pick_apple(red_apple1)
    red_apple1.pick()

    tree.can_pick_apple(green_apple1)
    green_apple1.pick()

    assert red_apple1.is_picked is True
    assert green_apple1.is_picked is True
