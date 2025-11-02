from utilities.api_client import assert_status, validate_json_schema
from pathlib import Path


def test_get_all_carts(api, schemas_root):
    resp = api.get("/carts")
    assert resp.status == 200
    data = resp.json()
    assert isinstance(data, list)
    schema = str(schemas_root / "cart_schema.json")
    for c in data:
        api.validate_schema(c, schema)


def test_get_cart_by_id(api, schemas_root):
    resp = api.get("/carts/1")
    assert resp.status == 200
    api.validate_schema(resp.json(), str(schemas_root / "cart_schema.json"))


def test_post_cart_success(api):
    payload = Path("TestData/cart_valid.json").read_text()
    resp = api.post("/carts", data=payload)
    assert resp.status in (200, 201)
    created = resp.json()
    assert "id" in created

def test_post_cart_400(api):
    resp = api.post("/carts", data="{}")  # Invalid payload
    assert resp.status == 400

def test_post_cart_401(api):
    resp = api.post("/carts", data="{}", headers={"Authorization": ""})
    assert resp.status == 401

def test_put_cart_success(api):
    payload = Path("TestData/cart_valid.json").read_text()
    resp = api.post("/carts", data=payload)
    cart_id = resp.json()["id"]
    update_payload = {"products": [{"productId": 1, "quantity": 3}]}
    resp_up = api.put(f"/carts/{cart_id}", json_data=update_payload)
    assert resp_up.status == 200

def test_put_cart_400(api):
    resp = api.put("/carts/1", json_data={})  # Invalid payload
    assert resp.status == 400

def test_put_cart_401(api):
    resp = api.put("/carts/1", json_data={}, headers={"Authorization": ""})
    assert resp.status == 401

def test_put_cart_404(api):
    resp = api.put("/carts/999999", json_data={"products": [{"productId": 1, "quantity": 3}]})
    assert resp.status == 404

def test_delete_cart_success(api):
    payload = Path("TestData/cart_valid.json").read_text()
    resp = api.post("/carts", data=payload)
    cart_id = resp.json()["id"]
    resp_del = api.delete(f"/carts/{cart_id}")
    assert resp_del.status in (200, 204)

def test_delete_cart_401(api):
    resp = api.delete("/carts/1", headers={"Authorization": ""})
    assert resp.status == 401

def test_delete_cart_404(api):
    resp = api.delete("/carts/999999")
    assert resp.status == 404

def test_get_cart_400(api):
    resp = api.get("/carts/invalid_id")
    assert resp.status == 400

def test_get_cart_401(api):
    resp = api.get("/carts/1", headers={"Authorization": ""})
    assert resp.status == 401
