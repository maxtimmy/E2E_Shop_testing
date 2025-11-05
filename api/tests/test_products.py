from api.clients.client import API

def test_products_list(api, httpx_mock):
    api_url = f"{api.base_url}/products"
    httpx_mock.add_response(method="GET", url=api_url, status_code=200, json={"items":[{"id":1,"name":"Phone","price":499.0,"currency":"EUR"}], "total":1})
    resp = api.products({"limit": 10, "offset": 0})
    assert resp.status_code == 200
    body = resp.json()
    assert body["total"] == 1
    assert isinstance(body["items"], list)
