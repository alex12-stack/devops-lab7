def test_list_users_empty(client):
    response = client.get("/api/v1/users/")

    assert response.status_code == 200
    assert response.json() == []


def test_create_and_read_user(client):
    user = {"name": "Alex", "age": 19, "male": True}
    created = client.post("/api/v1/users/", json=user)

    assert created.status_code == 201
    user_id = created.json()
    assert isinstance(user_id, int)

    detail = client.get(f"/api/v1/users/{user_id}")
    assert detail.status_code == 200
    assert detail.json() == {"id": user_id, **user}
    assert client.get("/api/v1/users/").json() == [{"id": user_id, **user}]


def test_get_missing_user(client):
    response = client.get("/api/v1/users/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_update_and_delete_user(client):
    user_id = client.post("/api/v1/users/", json={"name": "Alex", "age": 19}).json()

    updated = client.put(f"/api/v1/users/{user_id}", json={"age": 20})
    assert updated.status_code == 204
    assert client.get(f"/api/v1/users/{user_id}").json()["age"] == 20

    deleted = client.delete("/api/v1/users", params={"user_id": user_id})
    assert deleted.status_code == 204
    assert client.get(f"/api/v1/users/{user_id}").status_code == 404
