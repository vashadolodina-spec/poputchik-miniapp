def test_route_generate_and_activate(auth_client, monkeypatch):
    monkeypatch.setattr(
        "app.routes.route.generate_route_variants",
        lambda _: {
            "fast": {"total_time_hours": 5, "stops": [{"time": "10:00", "name": "A"}]},
            "rich": {"total_time_hours": 7, "stops": [{"time": "11:00", "name": "B"}]},
            "gastro": {"total_time_hours": 6, "stops": [{"time": "12:00", "name": "C"}]},
        },
    )

    generated = auth_client.post(
        "/api/routes/generate",
        json={"from_city": "Москва", "to_city": "Казань", "prompt": "Москва -> Казань"},
    )
    assert generated.status_code == 200
    assert "fast" in generated.json()

    activated = auth_client.post(
        "/api/routes/101/activate",
        json={"variant": "fast", "timeline": [{"name": "A"}], "hotels": [{"name": "H"}]},
    )
    assert activated.status_code == 200
    assert activated.json()["is_active"] is True
