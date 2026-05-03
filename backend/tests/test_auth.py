from app.security import telegram_auth


def test_telegram_auth_returns_token(client, monkeypatch):
    monkeypatch.setattr(
        telegram_auth,
        "validate_telegram_init_data",
        lambda _: {"user": '{"id": 123456, "first_name": "Dasha", "username": "dasha"}'},
    )

    response = client.post("/api/auth/telegram", json={"init_data": "abc"})
    assert response.status_code == 200
    payload = response.json()
    assert payload["access_token"]
    assert payload["user"]["telegram_id"] == 123456
