import requests

BASE = "http://rest-service:5002/api/users"

def test_create_user():
    r = requests.post(BASE, json={"name":"Alice","email":"alice@mail.com"})
    assert r.status_code == 201
    data = r.json()
    assert "id" in data and data["name"] == "Alice"

def test_get_users():
    r = requests.get(BASE)
    assert r.status_code == 200
    assert isinstance(r.json(), list)

def test_get_user_not_found():
    r = requests.get(BASE + "/999")
    assert r.status_code == 404

def test_update_user():
    u = requests.post(BASE, json={"name":"Bob","email":"bob@mail.com"}).json()
    r = requests.put(BASE + f"/{u['id']}", json={"name":"Bobby"})
    assert r.json()["name"] == "Bobby"

def test_delete_user():
    u = requests.post(BASE, json={"name":"Charlie","email":"charlie@mail.com"}).json()
    r = requests.delete(BASE + f"/{u['id']}")
    assert r.status_code == 204
