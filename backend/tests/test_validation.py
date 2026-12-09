def test_create_user_rejects_missing_age(client):
    response = client.post("/api/v1/users/", json={"name": "Alex"})

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "age"]
