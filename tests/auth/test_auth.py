from utilities.api_client import assert_status, validate_json_schema
from pathlib import Path
import json


def test_post_login_success(api, schemas_root):
    payload = json.loads(Path("TestData/auth_valid.json").read_text())
    resp = api.post("/auth/login", json_data=payload)
    assert resp.status in (200, 201)
    body = resp.json()
    api.validate_schema(body, str(schemas_root / "auth_schema.json"))

def test_post_login_400(api):
    resp = api.post("/auth/login", json_data={})  # Invalid payload
    assert resp.status == 400

def test_post_login_401(api):
    resp = api.post("/auth/login", json_data={"username": "invalid", "password": "bad"})
    assert resp.status == 401

def test_post_login_404(api):
    resp = api.post("/auth/invalid_endpoint", json_data={"username": "user", "password": "pass"})
    assert resp.status == 404
