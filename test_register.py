import httpx
import json

url = "http://localhost:8000/auth/register"
payload = {
    "email": "test_httpx@example.com",
    "password": "password123",
    "full_name": "HTTPX User",
    "role": "student"
}
headers = {
    "Content-Type": "application/json"
}

try:
    response = httpx.post(url, json=payload, headers=headers)
    print(f"Status Code: {response.status_code}")
    print(f"Response Body: {response.text}")
    print(f"Response Headers: {response.headers}")
except Exception as e:
    print(f"Request failed: {e}")
