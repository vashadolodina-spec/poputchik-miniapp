def test_payment_webhook_idempotent(auth_client):
    payload = {
        "payment_id": "pay_123",
        "telegram_id": 1,
        "plan": "individual",
        "amount": 349,
        "status": "paid"
    }
    first = auth_client.post("/api/webhook/telegram-payment", json=payload)
    second = auth_client.post("/api/webhook/telegram-payment", json=payload)

    assert first.status_code == 200
    assert second.status_code == 200
    assert first.json()["payment_id"] == second.json()["payment_id"]
