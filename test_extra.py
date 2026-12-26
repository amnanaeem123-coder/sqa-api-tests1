import requests

BASE = "https://jsonplaceholder.typicode.com"


def test_get_post_1_returns_200():
    r = requests.get(f"{BASE}/posts/1", timeout=10)
    assert r.status_code == 200
    assert r.json()["id"] == 1


def test_create_post_returns_201():
    data = {"title": "lab14", "body": "ci test", "userId": 1}
    r = requests.post(f"{BASE}/posts", json=data, timeout=10)
    assert r.status_code == 201
    assert r.json()["title"] == "lab14"
