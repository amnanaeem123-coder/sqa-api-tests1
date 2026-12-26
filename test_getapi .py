import requests

BASE = "https://jsonplaceholder.typicode.com"


def test_get_single_post_returns_200():
    r = requests.get(f"{BASE}/posts/1", timeout=10)
    assert r.status_code == 200
    assert r.json()["id"] == 1


def test_post_has_all_fields():
    r = requests.get(f"{BASE}/posts/1", timeout=10)
    data = r.json()
    for field in ("userId", "id", "title", "body"):
        assert field in data


def test_posts_of_user_1():
    r = requests.get(f"{BASE}/posts", params={"userId": 1}, timeout=10)
    assert r.status_code == 200
    for post in r.json():
        assert post["userId"] == 1


def test_user_has_valid_email():
    r = requests.get(f"{BASE}/users/1", timeout=10)
    assert r.status_code == 200
    assert "@" in r.json()["email"]


def test_missing_post_returns_404():
    r = requests.get(f"{BASE}/posts/9999", timeout=10)
    assert r.status_code == 404
