# Test API endpoints
import requests
import json

BASE_URL = "http://localhost:8000/api"

def test_health():
    """Test health endpoint"""
    resp = requests.get("http://localhost:8000/health")
    print(f"[GET /health] {resp.status_code}: {resp.json()}")
    return resp.status_code == 200

def test_medications():
    """Test medications endpoint"""
    resp = requests.get(f"{BASE_URL}/medications")
    print(f"[GET /medications] {resp.status_code}: {len(resp.json())} items")
    return resp.status_code == 200

def test_users():
    """Test users endpoint"""
    resp = requests.get(f"{BASE_URL}/users")
    print(f"[GET /users] {resp.status_code}: {len(resp.json())} items")
    return resp.status_code == 200

def test_reminders():
    """Test reminders endpoint"""
    resp = requests.get(f"{BASE_URL}/reminders")
    print(f"[GET /reminders] {resp.status_code}: {len(resp.json())} items")
    return resp.status_code == 200

def test_devices():
    """Test devices endpoint"""
    resp = requests.get(f"{BASE_URL}/devices")
    print(f"[GET /devices] {resp.status_code}: {len(resp.json())} items")
    return resp.status_code == 200

def main():
    print("=== Testing API Endpoints ===\n")
    
    if not test_health():
        print("ERROR: Server not running!")
        return
    
    test_medications()
    test_users()
    test_reminders()
    test_devices()
    
    print("\n=== API Test Complete ===")

if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.ConnectionError:
        print("ERROR: Cannot connect to server. Is it running?")