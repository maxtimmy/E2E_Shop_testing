import json
from jsonschema import validate
from api.clients.client import API
from api.data.factory import valid_order, invalid_order_negative_qty
import pathlib

ORDER_SCHEMA = json.loads(pathlib.Path("api/schemas/order_schema.json").read_text(encoding="utf-8"))

def test_create_order_success(api, httpx_mock):
    payload = valid_order()
    url = f"{api.base_url}/orders"
    httpx_mock.add_response(method="POST", url=url, status_code=201, json={"id":101,"status":"created","items":payload["items"],"total":499.0,"currency":"EUR"})
    resp = api.create_order(payload)
    assert resp.status_code == 201
    data = resp.json()
    validate(instance=data, schema=ORDER_SCHEMA)

def test_create_order_negative_qty_422(api, httpx_mock):
    payload = invalid_order_negative_qty()
    url = f"{api.base_url}/orders"
    httpx_mock.add_response(method="POST", url=url, status_code=422, json={"error":"qty must be >= 1"})
    resp = api.create_order(payload)
    assert resp.status_code == 422

def test_get_order_404(api, httpx_mock):
    url = f"{api.base_url}/orders/9999"
    httpx_mock.add_response(method="GET", url=url, status_code=404, json={"error":"not found"})
    resp = api.get_order(9999)
    assert resp.status_code == 404
