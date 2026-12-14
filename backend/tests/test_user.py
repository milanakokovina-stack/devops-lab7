def test_get_existing_user(client):
    response = client.post(
        "/api/v1/users/",
        json={"name": "Иван", "age": 25, "male": True}
    )
    user_id = response.json()

    response = client.get(f"/api/v1/users/{user_id}")

    assert response.status_code == 200
    assert response.json() == {
        "id": user_id,
        "name": "Иван",
        "age": 25,
        "male": True
    }


def test_get_nonexistent_user(client):
    response = client.get("/api/v1/users/9999")

    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"


def test_create_user(client):
    response = client.post(
        "/api/v1/users/",
        json={"name": "Анна", "age": 22, "male": False}
    )

    assert response.status_code == 201
    user_id = response.json()
    assert isinstance(user_id, int)

    response = client.get(f"/api/v1/users/{user_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Анна"


def test_get_users(client):
    client.post(
        "/api/v1/users/",
        json={"name": "Иван", "age": 25, "male": True}
    )

    response = client.get("/api/v1/users/")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Иван"


def test_update_user(client):
    create_response = client.post(
        "/api/v1/users/",
        json={"name": "Иван", "age": 25, "male": True}
    )
    user_id = create_response.json()

    response = client.put(
        f"/api/v1/users/{user_id}",
        json={"name": "Пётр", "age": 30}
    )

    assert response.status_code == 204

    response = client.get(f"/api/v1/users/{user_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Пётр"
    assert response.json()["age"] == 30


def test_delete_user(client):
    create_response = client.post(
        "/api/v1/users/",
        json={"name": "Иван", "age": 25, "male": True}
    )
    user_id = create_response.json()

    response = client.delete(
        "/api/v1/users",
        params={"user_id": user_id}
    )

    assert response.status_code == 204

    response = client.get(f"/api/v1/users/{user_id}")

    assert response.status_code == 404
