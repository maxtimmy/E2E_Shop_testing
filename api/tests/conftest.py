import os
import pytest
from api.clients.client import API

@pytest.fixture
def base_url(monkeypatch):
    url = "http://localhost:8080"
    monkeypatch.setenv("BASE_URL", url)
    return url

@pytest.fixture
def api(base_url):
    client = API(base_url=base_url)
    yield client
    client.close()
