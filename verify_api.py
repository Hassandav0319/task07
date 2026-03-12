import requests
import sys

BASE_URL = "http://127.0.0.1:8000"

def test_signup():
    print("Testing Signup...")
    payload = {
        "name": "Test User",
        "email": "test@example.com",
        "password": "password123"
    }
    response = requests.post(f"{BASE_URL}/signup", json=payload)
    print(f"Signup Response: {response.status_code}, {response.json()}")
    
    print("Testing Duplicate Signup...")
    response = requests.post(f"{BASE_URL}/signup", json=payload)
    print(f"Duplicate Signup Response: {response.status_code}, {response.json()}")

def test_login():
    print("\nTesting Login...")
    payload = {
        "email": "test@example.com",
        "password": "wrongpassword"
    }
    response = requests.post(f"{BASE_URL}/login", json=payload)
    print(f"Wrong Password Login Response: {response.status_code}, {response.json()}")
    
    payload["password"] = "password123"
    response = requests.post(f"{BASE_URL}/login", json=payload)
    print(f"Correct Login Response: {response.status_code}")
    return response.json().get("access_token")

def test_chat(token):
    print("\nTesting Chat...")
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"prompt": "Hello AI, say hi!"}
    
    # Test without token
    print("Testing Chat without Token...")
    response = requests.post(f"{BASE_URL}/chat", json=payload)
    print(f"No Token Chat Response: {response.status_code}")
    
    # Test with token
    print("Testing Chat with Token...")
    response = requests.post(f"{BASE_URL}/chat", json=payload, headers=headers)
    print(f"Chat Response: {response.status_code}, {response.json()}")

def test_history(token):
    print("\nTesting History...")
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(f"{BASE_URL}/history", headers=headers)
    print(f"History Response: {response.status_code}, {len(response.json())} items found.")

if __name__ == "__main__":
    try:
        test_signup()
        token = test_login()
        if token:
            test_chat(token)
            test_history(token)
        else:
            print("Failed to get token, skipping chat/history tests.")
    except requests.exceptions.ConnectionError:
        print(f"Error: Could not connect to the server at {BASE_URL}.")
        print("Make sure the FastAPI server is running (e.g., 'uvicorn app.main:app --port 8000')")
    except Exception as e:
        print(f"Error during testing: {e}")
