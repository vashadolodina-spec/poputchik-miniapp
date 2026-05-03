def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    payload = response.json()
    assert "status" in payload
    assert "database" in payload
    assert "redis" in payload
    assert isinstance(payload["database"], bool)
    assert isinstance(payload["redis"], bool)
