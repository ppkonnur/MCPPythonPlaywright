"""Utility helpers for API tests: schema validation and common assertions."""
import json
from pathlib import Path
from jsonschema import validate, ValidationError
from typing import Any


def load_schema(schema_path: str):
    p = Path(schema_path)
    if not p.is_file():
        # Try relative to repository root
        p = Path(__file__).resolve().parents[1] / schema_path
    with p.open() as f:
        return json.load(f)


def validate_json_schema(instance: dict, schema_path: str):
    """Validate a JSON instance (dict) against a JSON Schema file.

    Raises AssertionError on validation failure.
    """
    schema = load_schema(schema_path)
    try:
        validate(instance=instance, schema=schema)
    except ValidationError as e:
        raise AssertionError(f"JSON schema validation error: {e.message}")


def load_json(path: str) -> Any:
    p = Path(path)
    with p.open() as f:
        return json.load(f)


def assert_status(response, expected_status: int):
    """Assert Playwright APIResponse status equals expected_status."""
    actual = response.status
    assert actual == expected_status, f"Expected status {expected_status}, got {actual}"
