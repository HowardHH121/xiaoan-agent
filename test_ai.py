# Test AI Chat API
import requests

url = "http://localhost:8000/api/ai/chat"
data = {"message": "hello"}
headers = {"Content-Type": "application/json"}

try:
    resp = requests.post(url, json=data, headers=headers, timeout=30)
    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.text}")
except Exception as e:
    print(f"Error: {e}")