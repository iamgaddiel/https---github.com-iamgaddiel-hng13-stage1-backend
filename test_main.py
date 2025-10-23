
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_string():
    response = client.post("/strings", json={"value": "hello world"})
    assert response.status_code == 201
    data = response.json()
    assert data["value"] == "hello world"
    assert "properties" in data
    assert data["properties"]["length"] == 11
    assert data["properties"]["word_count"] == 2

def test_create_duplicate_string():
    client.post("/strings", json={"value": "unique string"})
    response = client.post("/strings", json={"value": "unique string"})
    assert response.status_code == 409

def test_get_string():
    client.post("/strings", json={"value": "test string"})
    response = client.get("/strings/test%20string")
    assert response.status_code == 200
    data = response.json()
    assert data["value"] == "test string"

def test_get_nonexistent_string():
    response = client.get("/strings/nonexistent")
    assert response.status_code == 404

def test_delete_string():
    client.post("/strings", json={"value": "to be deleted"})
    response = client.delete("/strings/to%20be%20deleted")
    assert response.status_code == 204
    response = client.get("/strings/to%20be%20deleted")
    assert response.status_code == 404

def test_get_all_strings_no_filter():
    # Clear the database for a clean test
    from main import db
    db.clear()
    client.post("/strings", json={"value": "string1"})
    client.post("/strings", json={"value": "string2"})
    response = client.get("/strings")
    assert response.status_code == 200
    data = response.json()
    assert data["count"] == 2

def test_filter_strings():
    from main import db
    db.clear()
    client.post("/strings", json={"value": "level"})
    client.post("/strings", json={"value": "hello world"})
    client.post("/strings", json={"value": "a"})

    response = client.get("/strings?is_palindrome=true")
    assert response.status_code == 200
    data = response.json()
    assert data["count"] == 2 # level and a
    assert data["data"][0]["value"] == "level"

    response = client.get("/strings?min_length=5")
    assert response.status_code == 200
    data = response.json()
    assert data["count"] == 2 # level and hello world

    response = client.get("/strings?word_count=2")
    assert response.status_code == 200
    data = response.json()
    assert data["count"] == 1
    assert data["data"][0]["value"] == "hello world"

def test_natural_language_filter():
    from main import db
    db.clear()
    client.post("/strings", json={"value": "racecar"})
    client.post("/strings", json={"value": "a man a plan a canal panama"})
    
    response = client.get("/strings/filter-by-natural-language?query=all%20single%20word%20palindromic%20strings")
    assert response.status_code == 200
    data = response.json()
    assert data["count"] == 1
    assert data["data"][0]["value"] == "racecar"
