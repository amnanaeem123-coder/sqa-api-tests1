import requests

BASE = "https://jsonplaceholder.typicode.com"


def test_create_post_returns_201():
    data = {"title": "lab13", "body": "post test", "userId": 1}
    r = requests.post(f"{BASE}/posts", json=data, timeout=10)
    assert r.status_code == 201


def test_create_post_echoes_data():
    data = {"title": "lab13", "body": "post test", "userId": 1}
    r = requests.post(f"{BASE}/posts", json=data, timeout=10)
    assert r.json()["title"] == data["title"]
    assert r.json()["userId"] == data["userId"]


def test_create_post_returns_new_id():
    data = {"title": "lab13", "body": "post test", "userId": 1}
    r = requests.post(f"{BASE}/posts", json=data, timeout=10)
    assert r.json()["id"] == 101


def test_update_post_with_put():
    data = {"id": 1, "title": "updated", "body": "new body", "userId": 1}
    r = requests.put(f"{BASE}/posts/1", json=data, timeout=10)
    assert r.status_code == 200
    assert r.json()["title"] == "updated"


def test_update_post_with_patch():
    r = requests.patch(f"{BASE}/posts/1", json={"title": "patched"}, timeout=10)
    assert r.status_code == 200
    assert r.json()["title"] == "patched"
