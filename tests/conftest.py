import pytest
import requests
import sqlite3

BASE_URL = "https://api.practicesoftwaretesting.com"

@pytest.fixture
def cart():
    response = requests.post(f"{BASE_URL}/carts" ,timeout=10)
    assert response.status_code == 201

    data = response.json()
    cart_id = data.get("id")
    assert cart_id is not None

    yield cart_id
    delete_response = requests.delete(f"{BASE_URL}/carts/{cart_id}", timeout=10)
    assert delete_response.status_code == 204


@pytest.fixture
def db():
    conn = sqlite3.connect("file:data/shop.db?mode=ro", uri=True)
    yield conn
    conn.close()




