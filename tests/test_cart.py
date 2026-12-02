import requests

BASE_URL = "https://api.practicesoftwaretesting.com"

def test_add_product_to_cart(cart):
    print(f"Created cart ID: {cart}")
    response = requests.get(f"{BASE_URL}/products", timeout=10)
    assert response.status_code == 200
    products = response.json()
    product_id = products['data'][0]['id']
    # Add the product to the cart
    add_response = requests.post(f"{BASE_URL}/carts/{cart}", json={"product_id": product_id, "quantity": 1}, timeout=10)
    assert add_response.status_code == 200
    # Read the cart to verify the product was added
    verify_response = requests.get(f"{BASE_URL}/carts/{cart}", timeout=10)
    assert verify_response.status_code == 200
    cart_data = verify_response.json()
    # Verify that the product was added to the cart
    assert 'cart_items' in cart_data
    assert len(cart_data['cart_items']) == 1
    assert cart_data['cart_items'][0]['quantity'] == 1
    assert cart_data['cart_items'][0]['product']['name'] == 'Combination Pliers'

def test_missing_quantity_is_rejected(cart):
    response = requests.get(f"{BASE_URL}/products", timeout=10)
    assert response.status_code == 200
    products = response.json()
    product_id = products['data'][0]['id']
    

    add_response = requests.post(f"{BASE_URL}/carts/{cart}", json={"product_id": product_id},headers={'Accept': 'application/json'}, timeout=10)
   
    assert add_response.status_code == 422
    print(add_response.json())