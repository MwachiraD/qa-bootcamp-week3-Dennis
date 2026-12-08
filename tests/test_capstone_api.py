import requests
import pytest

BASE_URL = "https://api.practicesoftwaretesting.com"

def test_capstone_create_and_retrieve_cart(cart):
    response = requests.get(f"{BASE_URL}/carts/{cart}", timeout=10)

    assert response.status_code == 200

    cart_data = response.json()

    assert cart_data["id"] == cart
    assert cart_data["cart_items"] == []


def test_capstone_add_product_to_cart(cart):
    # Retrieve available products
    products_response = requests.get(
        f"{BASE_URL}/products",
        timeout=10
    )
    assert products_response.status_code == 200

    products = products_response.json()
    product_id = products["data"][0]["id"]

    # Add the product to the cart
    add_response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": product_id,
            "quantity": 1
        },
        timeout=10
    )

    assert add_response.status_code == 200
    assert add_response.json()["result"] == "item added or updated"

    # Retrieve the cart and verify its contents
    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10
    )

    assert cart_response.status_code == 200

    cart_data = cart_response.json()

    assert len(cart_data["cart_items"]) == 1
    assert cart_data["cart_items"][0]["product_id"] == product_id
    assert cart_data["cart_items"][0]["quantity"] == 1




@pytest.mark.parametrize("quantity", [1, 2])
def test_capstone_add_different_quantities(cart, quantity):
    products_response = requests.get(
        f"{BASE_URL}/products",
        timeout=10
    )
    assert products_response.status_code == 200

    product_id = products_response.json()["data"][0]["id"]

    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": product_id,
            "quantity": quantity
        },
        timeout=10
    )

    assert response.status_code == 200

    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10
    )
    assert cart_response.status_code == 200

    cart_data = cart_response.json()

    assert len(cart_data["cart_items"]) == 1
    assert cart_data["cart_items"][0]["product_id"] == product_id
    assert cart_data["cart_items"][0]["quantity"] == quantity

