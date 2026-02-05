from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from src.domain.value_objects import AppleColor
from src.domain.exceptions import (
    CannotPickLastRedAppleError,
    CannotPickGreenAppleError,
    AppleAlreadyPickedError,
    MustHaveAtLeastOneAppleError
)


class Apple:
    def __init__(
        self,
        id: UUID,
        tree_id: UUID,
        color: AppleColor,
        is_picked: bool,
        created_at: datetime
    ):
        self.id = id
        self.tree_id = tree_id
        self.color = color
        self.is_picked = is_picked
        self.created_at = created_at

    def pick(self) -> None:
        if self.is_picked:
            raise AppleAlreadyPickedError()

        self.is_picked = True

    @staticmethod
    def create(tree_id: UUID, color: AppleColor) -> "Apple":
        return Apple(
            id=uuid4(),
            tree_id=tree_id,
            color=color,
            is_picked=False,
            created_at=datetime.utcnow()
        )


class Tree:
    def __init__(
        self,
        id: UUID,
        created_at: datetime,
        apples: Optional[list[Apple]] = None
    ):
        self.id = id
        self.created_at = created_at
        self.apples = apples or []

    def can_pick_apple(self, apple: Apple) -> None:
        if apple.is_picked:
            raise AppleAlreadyPickedError()

        unpicked_apples = [a for a in self.apples if not a.is_picked]
        unpicked_red = [a for a in unpicked_apples if a.color == AppleColor.RED]
        unpicked_green = [a for a in unpicked_apples if a.color == AppleColor.GREEN]

        if len(unpicked_apples) <= 1:
            raise MustHaveAtLeastOneAppleError()

        if apple.color == AppleColor.RED and len(unpicked_red) <= 1:
            raise CannotPickLastRedAppleError()

        if apple.color == AppleColor.GREEN and len(unpicked_green) < 2:
            raise CannotPickGreenAppleError()

    @staticmethod
    def create() -> "Tree":
        return Tree(id=uuid4(), created_at=datetime.utcnow(), apples=[])
