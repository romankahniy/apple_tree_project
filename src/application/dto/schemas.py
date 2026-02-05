from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict

from src.domain.value_objects import AppleColor


class AppleResponse(BaseModel):
    id: UUID
    tree_id: UUID
    color: AppleColor
    is_picked: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class TreeResponse(BaseModel):
    id: UUID
    created_at: datetime
    apples: list[AppleResponse]

    model_config = ConfigDict(from_attributes=True)


class ErrorResponse(BaseModel):
    code: str
    message: str
