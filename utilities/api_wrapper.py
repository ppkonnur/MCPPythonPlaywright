import json
import logging
from typing import Optional
from pathlib import Path

from .api_client import validate_json_schema


class ApiWrapper:
    """A thin wrapper around Playwright's APIRequestContext to centralize auth and logging.

    Methods return Playwright APIResponse objects. Usage:
        api = ApiWrapper(api_request_context)
        resp = api.get('/products')
    """

    def __init__(self, api_context, logger: Optional[logging.Logger] = None):
        self.ctx = api_context
        self.logger = logger or logging.getLogger("ApiWrapper")
        self.token = None

    def _log_request(self, method: str, url: str, **kwargs):
        self.logger.info(f"REQUEST {method} {url} - {kwargs}")

    def _log_response(self, response):
        try:
            body = response.json()
        except Exception:
            body = "<non-json>"
        self.logger.info(f"RESPONSE {response.status} {response.url} - {body}")

    def authenticate(self, username: str, password: str):
        payload = {"username": username, "password": password}
        self._log_request("POST", "/auth/login", json=payload)
        # Playwright APIRequestContext expects raw data; send JSON string with proper header
        resp = self.ctx.post("/auth/login", data=json.dumps(payload), headers=self._merge_headers({"Content-Type": "application/json"}))
        self._log_response(resp)
        if resp.status in (200, 201):
            try:
                token = resp.json().get("token")
                self.token = token
                # set Authorization header for subsequent requests by creating a new context header override
                if token:
                    # Playwright APIRequestContext doesn't support updating headers in place easily; create wrapper-level header usage
                    self._auth_header = {"Authorization": f"Bearer {token}"}
            except Exception:
                pass
        return resp

    def _merge_headers(self, headers=None):
        out = {}
        if getattr(self, "_auth_header", None):
            out.update(self._auth_header)
        if headers:
            out.update(headers)
        return out or None

    def get(self, path: str, params: dict = None, headers: dict = None):
        self._log_request("GET", path, params=params, headers=headers)
        resp = self.ctx.get(path, params=params, headers=self._merge_headers(headers))
        self._log_response(resp)
        return resp

    def post(self, path: str, json_data=None, data=None, headers: dict = None):
        self._log_request("POST", path, json=json_data or data, headers=headers)
        # Playwright accepts data or json; prefer json when provided
        if json_data is not None:
            # send as JSON string with Content-Type header
            resp = self.ctx.post(path, data=json.dumps(json_data), headers=self._merge_headers({**(headers or {}), **{"Content-Type": "application/json"}}))
        else:
            resp = self.ctx.post(path, data=data, headers=self._merge_headers(headers))
        self._log_response(resp)
        return resp

    def put(self, path: str, json_data=None, data=None, headers: dict = None):
        self._log_request("PUT", path, json=json_data or data, headers=headers)
        if json_data is not None:
            resp = self.ctx.put(path, data=json.dumps(json_data), headers=self._merge_headers({**(headers or {}), **{"Content-Type": "application/json"}}))
        else:
            resp = self.ctx.put(path, data=data, headers=self._merge_headers(headers))
        self._log_response(resp)
        return resp

    def delete(self, path: str, headers: dict = None):
        self._log_request("DELETE", path, headers=headers)
        resp = self.ctx.delete(path, headers=self._merge_headers(headers))
        self._log_response(resp)
        return resp

    def validate_schema(self, instance: dict, schema_path: str):
        validate_json_schema(instance, schema_path)
