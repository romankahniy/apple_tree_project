from uuid import UUID
from fastapi import APIRouter, Depends, status

from src.application.dto.schemas import TreeResponse, AppleResponse
from src.application.services import TreeService, AppleService
from src.presentation.dependencies import get_tree_service, get_apple_service

router = APIRouter()


@router.post(
    "/trees",
    response_model=TreeResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Plant a Tree",
    description="Creates a tree and automatically creates 3-10 apples with at least one red and one green apple"
)
async def plant_tree(
    tree_service: TreeService = Depends(get_tree_service)
) -> TreeResponse:
    tree = await tree_service.plant_tree()
    return TreeResponse.model_validate(tree)


@router.get(
    "/trees/{tree_id}",
    response_model=TreeResponse,
    status_code=status.HTTP_200_OK,
    summary="Get a Tree",
    description="Returns the tree with all apples (with color and status)"
)
async def get_tree(
    tree_id: UUID, tree_service: TreeService = Depends(get_tree_service)
) -> TreeResponse:
    tree = await tree_service.get_tree(tree_id)
    if not tree:
        raise ValueError("Tree not found")
    return TreeResponse.model_validate(tree)


@router.post(
    "/apples/{apple_id}/pick",
    response_model=AppleResponse,
    status_code=status.HTTP_200_OK,
    summary="Pick an Apple",
    description="Marks the apple as picked. Returns error 400 with invariant code if violated."
)
async def pick_apple(
    apple_id: UUID, apple_service: AppleService = Depends(get_apple_service)
) -> AppleResponse:
    apple = await apple_service.pick_apple(apple_id)
    return AppleResponse.model_validate(apple)
