import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_plant_tree(client: AsyncClient):
    response = await client.post("/trees")

    assert response.status_code == 201
    data = response.json()

    assert "id" in data
    assert "created_at" in data
    assert "apples" in data

    apples = data["apples"]
    assert 3 <= len(apples) <= 10

    colors = [a["color"] for a in apples]
    assert "red" in colors
    assert "green" in colors

    assert all(not a["is_picked"] for a in apples)


@pytest.mark.asyncio
async def test_get_tree(client: AsyncClient):
    plant_response = await client.post("/trees")
    tree_id = plant_response.json()["id"]

    response = await client.get(f"/trees/{tree_id}")

    assert response.status_code == 200
    data = response.json()

    assert data["id"] == tree_id
    assert "apples" in data


@pytest.mark.asyncio
async def test_get_nonexistent_tree(client: AsyncClient):
    from uuid import uuid4

    response = await client.get(f"/trees/{uuid4()}")

    assert response.status_code == 404
    data = response.json()
    assert data["code"] == "NOT_FOUND"


@pytest.mark.asyncio
async def test_pick_apple_success(client: AsyncClient):
    plant_response = await client.post("/trees")
    tree_data = plant_response.json()
    apples = tree_data["apples"]

    red_apples = [a for a in apples if a["color"] == "red"]
    green_apples = [a for a in apples if a["color"] == "green"]

    if len(red_apples) > 1 and len(apples) > 2:
        apple_to_pick = red_apples[0]
    elif len(green_apples) >= 2 and len(apples) > 2:
        apple_to_pick = green_apples[0]
    else:
        pytest.skip("Cannot find safe apple to pick")

    apple_id = apple_to_pick["id"]

    response = await client.post(f"/apples/{apple_id}/pick")

    assert response.status_code == 200
    data = response.json()

    assert data["id"] == apple_id
    assert data["is_picked"] is True


@pytest.mark.asyncio
async def test_pick_already_picked_apple(client: AsyncClient):
    plant_response = await client.post("/trees")
    tree_data = plant_response.json()
    apples = tree_data["apples"]

    red_apples = [a for a in apples if a["color"] == "red"]
    if len(red_apples) <= 1:
        pytest.skip("Need multiple red apples")

    apple_id = red_apples[0]["id"]

    await client.post(f"/apples/{apple_id}/pick")

    response = await client.post(f"/apples/{apple_id}/pick")

    assert response.status_code == 400
    data = response.json()
    assert data["code"] == "APPLE_ALREADY_PICKED"


@pytest.mark.asyncio
async def test_cannot_pick_last_red_apple(client: AsyncClient):
    for _ in range(10):
        plant_response = await client.post("/trees")
        tree_data = plant_response.json()
        apples = tree_data["apples"]

        red_apples = [a for a in apples if a["color"] == "red"]
        green_apples = [a for a in apples if a["color"] == "green"]

        if len(red_apples) == 1 and len(green_apples) >= 2:
            red_apple_id = red_apples[0]["id"]

            response = await client.post(f"/apples/{red_apple_id}/pick")

            assert response.status_code == 400
            data = response.json()
            assert data["code"] == "CANNOT_PICK_LAST_RED_APPLE"
            return

    pytest.skip("Could not generate suitable tree configuration")


@pytest.mark.asyncio
async def test_health_check(client: AsyncClient):
    response = await client.get("/")

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
