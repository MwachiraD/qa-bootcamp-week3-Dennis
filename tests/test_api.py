import requests

def test_get_products():
    r = requests.get('https://api.practicesoftwaretesting.com/products', timeout=10)
    assert r.status_code == 200

    response = r.json()
    assert 'total' in response
    assert isinstance(response['total'], int)
    assert response['total'] > 0
    assert 'data' in response
    product = response['data'][0]
    assert 'name' in product
    assert product['name'] 
    assert 'price' in product
    assert isinstance(product['price'], (int, float))

    
