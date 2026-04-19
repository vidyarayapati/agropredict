import os
from typing import Any, Tuple

import httpx
import streamlit as st

BASE_URL = os.getenv("AGRO_API_URL", "http://localhost:5000").rstrip("/")
ML_URL = os.getenv("AGRO_ML_URL", "http://localhost:8000").rstrip("/")


def _detail_from_response(response: httpx.Response) -> str:
    try:
        data = response.json()
        detail = data.get("detail")
        if isinstance(detail, list):
            parts = []
            for item in detail:
                if isinstance(item, dict):
                    loc = item.get("loc", [])
                    msg = item.get("msg", "")
                    parts.append(f"{loc}: {msg}".strip())
                else:
                    parts.append(str(item))
            return "; ".join(parts) if parts else response.text
        if detail is not None:
            return str(detail)
    except Exception:
        pass
    return response.text or "Request failed"


def get_headers() -> dict[str, str]:
    token = st.session_state.get("token")
    if token:
        return {"Authorization": f"Bearer {token}"}
    return {}


def _safe_request(
    method: str,
    url: str,
    *,
    json: dict | None = None,
    params: dict | None = None,
    headers: dict | None = None,
    timeout: float = 30.0,
) -> Tuple[Any, int]:
    try:
        with httpx.Client(timeout=timeout) as client:
            response = client.request(
                method, url, json=json, params=params, headers=headers or {}
            )
        if response.status_code >= 400:
            return {"detail": _detail_from_response(response)}, response.status_code
        if not response.content:
            return {}, response.status_code
        try:
            return response.json(), response.status_code
        except Exception:
            return {}, response.status_code
    except httpx.TimeoutException:
        return {"detail": "The server took too long to respond. Try again."}, 504
    except httpx.ConnectError:
        return {
            "detail": "Cannot reach the API. Start the backend "
            "(port 5000) or check your network connection."
        }, 503
    except httpx.RequestError as exc:
        return {"detail": f"Network error: {exc!s}"}, 503
    except Exception as exc:
        return {"detail": f"Unexpected error: {exc!s}"}, 500


def signup(name, email, password, state, farm_size):
    return _safe_request(
        "POST",
        f"{BASE_URL}/api/auth/signup",
        json={
            "name": name,
            "email": email,
            "password": password,
            "state": state,
            "farm_size": farm_size,
        },
    )


def login(email, password):
    return _safe_request(
        "POST",
        f"{BASE_URL}/api/auth/login",
        json={"email": email, "password": password},
    )


def predict(inputs: dict):
    return _safe_request(
        "POST",
        f"{BASE_URL}/api/predictions/predict",
        json=inputs,
        headers=get_headers(),
        timeout=45.0,
    )


def get_history(page=1):
    return _safe_request(
        "GET",
        f"{BASE_URL}/api/predictions/history",
        params={"page": page},
        headers=get_headers(),
    )


def get_stats():
    return _safe_request(
        "GET",
        f"{BASE_URL}/api/history/stats",
        headers=get_headers(),
    )


def delete_prediction(pred_id: str):
    return _safe_request(
        "DELETE",
        f"{BASE_URL}/api/predictions/{pred_id}",
        headers=get_headers(),
    )


def get_crops():
    try:
        with httpx.Client(timeout=15.0) as client:
            response = client.get(f"{ML_URL}/crops")
        if response.status_code >= 400:
            return []
        return response.json().get("crops", [])
    except Exception:
        return []
