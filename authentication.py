import requests

BASE_URL = "https://identitytoolkit.googleapis.com/v1/accounts"

def _auth_request(endpoint, email, password, api_key):
    url = f"{BASE_URL}:{endpoint}?key={api_key}"
    payload = {"email": email, "password": password, "returnSecureToken": True}
    try:
        response = requests.post(url, json=payload, timeout=20)
        return response.json(), response.status_code
    except requests.RequestException as exc:
        return {"error": {"message": str(exc)}}, 0

def sign_up(email, password, api_key):
    return _auth_request("signUp", email, password, api_key)

def sign_in(email, password, api_key):
    return _auth_request("signInWithPassword", email, password, api_key)
