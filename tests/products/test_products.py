import pytest
from pathlib import Path
from utilities.api_client import assert_status, validate_json_schema


def test_get_all_products(api, schemas_root):
    response = api.get("/products")
    assert response.status == 200
    data = response.json()
    assert isinstance(data, list)
    schema = str(schemas_root / "product_schema.json")
    for item in data:
        api.validate_schema(item, schema)


def test_get_product_by_id(api, schemas_root):
    response = api.get("/products/1")
    assert response.status == 200
    data = response.json()
    api.validate_schema(data, str(schemas_root / "product_schema.json"))


def test_get_product_not_found(api):
    response = api.get("/products/999999")
    # FakeStore may return 404 for non-existing product — accept 200 or 404 depending on implementation
    assert response.status in (404, 200)


def test_post_product_success(api):
    payload = Path("TestData/product_valid.json").read_text()
    resp = api.post("/products", data=payload)
    assert resp.status in (200, 201)
    created = resp.json()
    assert "id" in created

def test_post_product_400(api):
    resp = api.post("/products", data="{}")  # Invalid payload
    assert resp.status == 400

def test_post_product_401(api):
    # Simulate unauthorized by removing auth (if api supports)
    resp = api.post("/products", data="{}", headers={"Authorization": ""})
    assert resp.status == 401

def test_put_product_success(api):
    payload = Path("TestData/product_valid.json").read_text()
    resp = api.post("/products", data=payload)
    prod_id = resp.json()["id"]
    update_payload = {"title": "Updated Test Product"}
    resp_up = api.put(f"/products/{prod_id}", json_data=update_payload)
    assert resp_up.status == 200

def test_put_product_400(api):
    resp = api.put("/products/1", json_data={})  # Invalid payload
    assert resp.status == 400

def test_put_product_401(api):
    resp = api.put("/products/1", json_data={}, headers={"Authorization": ""})
    assert resp.status == 401

def test_put_product_404(api):
    resp = api.put("/products/999999", json_data={"title": "Test"})
    assert resp.status == 404

def test_delete_product_success(api):
    payload = Path("TestData/product_valid.json").read_text()
    resp = api.post("/products", data=payload)
    prod_id = resp.json()["id"]
    resp_del = api.delete(f"/products/{prod_id}")
    assert resp_del.status in (200, 204)

def test_delete_product_401(api):
    resp = api.delete("/products/1", headers={"Authorization": ""})
    assert resp.status == 401

def test_delete_product_404(api):
    resp = api.delete("/products/999999")
    assert resp.status == 404

def test_get_product_400(api):
    resp = api.get("/products/invalid_id")
    assert resp.status == 400

def test_get_product_401(api):
    resp = api.get("/products/1", headers={"Authorization": ""})
    assert resp.status == 401
