from utilities.api_client import assert_status, validate_json_schema
from pathlib import Path


def test_get_all_users(api, schemas_root):
    resp = api.get("/users")
    assert resp.status == 200
    data = resp.json()
    assert isinstance(data, list)
    schema = str(schemas_root / "user_schema.json")
    for u in data:
        api.validate_schema(u, schema)


def test_get_user_by_id(api, schemas_root):
    resp = api.get("/users/1")
    assert resp.status == 200
    api.validate_schema(resp.json(), str(schemas_root / "user_schema.json"))


def test_post_user_success(api):
    payload = Path("TestData/user_valid.json").read_text()
    resp = api.post("/users", data=payload)
    assert resp.status in (200, 201)
    created = resp.json()
    assert "id" in created

def test_post_user_400(api):
    resp = api.post("/users", data="{}")  # Invalid payload
    assert resp.status == 400

def test_post_user_401(api):
    resp = api.post("/users", data="{}", headers={"Authorization": ""})
    assert resp.status == 401

def test_put_user_success(api):
    payload = Path("TestData/user_valid.json").read_text()
    resp = api.post("/users", data=payload)
    user_id = resp.json()["id"]
    resp_up = api.put(f"/users/{user_id}", json_data={"username": "updated_user"})
    assert resp_up.status == 200

def test_put_user_400(api):
    resp = api.put("/users/1", json_data={})  # Invalid payload
    assert resp.status == 400

def test_put_user_401(api):
    resp = api.put("/users/1", json_data={}, headers={"Authorization": ""})
    assert resp.status == 401

def test_put_user_404(api):
    resp = api.put("/users/999999", json_data={"username": "test"})
    assert resp.status == 404

def test_delete_user_success(api):
    payload = Path("TestData/user_valid.json").read_text()
    resp = api.post("/users", data=payload)
    user_id = resp.json()["id"]
    resp_del = api.delete(f"/users/{user_id}")
    assert resp_del.status in (200, 204)

def test_delete_user_401(api):
    resp = api.delete("/users/1", headers={"Authorization": ""})
    assert resp.status == 401

def test_delete_user_404(api):
    resp = api.delete("/users/999999")
    assert resp.status == 404

def test_get_user_400(api):
    resp = api.get("/users/invalid_id")
    assert resp.status == 400

def test_get_user_401(api):
    resp = api.get("/users/1", headers={"Authorization": ""})
    assert resp.status == 401
