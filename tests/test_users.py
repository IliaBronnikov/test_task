import pytest


@pytest.mark.asyncio
async def test_create_user(client):
    payload = {"login": "alice_create", "role": "internal"}
    r = await client.post("/users", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert data["login"] == "alice_create"


@pytest.mark.asyncio
async def test_get_user(client):
    payload = {"login": "alice_get", "role": "internal"}
    r = await client.post("/users", json=payload)
    assert r.status_code == 201
    data = r.json()
    user_id = data["id"]

    r = await client.get(f"/users/{user_id}")
    assert r.status_code == 200
    assert r.json()["login"] == "alice_get"


@pytest.mark.asyncio
async def test_list_users(client):
    payload = {"login": "alice_list", "role": "internal"}
    r = await client.post("/users", json=payload)
    assert r.status_code == 201

    r = await client.get("/users")
    assert r.status_code == 200
    arr = r.json()
    assert isinstance(arr, list) and any(u["login"] == "alice_list" for u in arr)


@pytest.mark.asyncio
async def test_update_user(client):
    payload = {"login": "alice_update", "role": "internal"}
    r = await client.post("/users", json=payload)
    assert r.status_code == 201
    data = r.json()
    user_id = data["id"]

    r = await client.put(f"/users/{user_id}", json={"login": "alice_updated"})
    assert r.status_code == 200
    assert r.json()["login"] == "alice_updated"


@pytest.mark.asyncio
async def test_delete_user(client):
    payload = {"login": "alice_delete", "role": "internal"}
    r = await client.post("/users", json=payload)
    assert r.status_code == 201
    data = r.json()
    user_id = data["id"]

    r = await client.delete(f"/users/{user_id}")
    assert r.status_code == 200

    r = await client.get(f"/users/{user_id}")
    assert r.status_code == 404
