from questions.q19_heatwave_api_key_auth.app import create_app


def test_heatwave_endpoint_requires_api_key() -> None:
    client = create_app("test-secret").test_client()

    unauthorized = client.get("/heatwave")
    authorized = client.get("/heatwave", headers={"X-API-Key": "test-secret"})

    assert unauthorized.status_code == 401
    assert authorized.status_code == 200
    assert authorized.get_json() == {"samples": 5, "heatwave_alerts": 3}


def test_api_key_is_required_for_app_creation(monkeypatch) -> None:
    monkeypatch.delenv("HEATWAVE_API_KEY", raising=False)

    try:
        create_app()
    except ValueError as error:
        assert "HEATWAVE_API_KEY" in str(error)
    else:
        raise AssertionError("Expected app creation to reject a missing API key")
