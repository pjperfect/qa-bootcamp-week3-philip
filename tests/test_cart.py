import requests

BASE_URL = "https://api.practicesoftwaretesting.com"
HEADERS = {"Accept": "application/json"}


def test_add_product(cart):
    print("Cart ID:", cart)

    r = requests.get(
        f"{BASE_URL}/products",
        timeout=10,
    )

    assert r.status_code == 200

    product_id = r.json()["data"][0]["id"]

    payload = {
        "product_id": product_id,
        "quantity": 1,
    }

    r = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json=payload,
        headers=HEADERS,
        timeout=10,
    )

    assert r.status_code == 200

    r = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10,
    )

    assert r.status_code == 200

    item = r.json()["cart_items"][0]

    assert item["product_id"] == product_id
    assert item["quantity"] == 1


def test_missing_quantity(cart):
    r = requests.get(
        f"{BASE_URL}/products",
        timeout=10,
    )

    assert r.status_code == 200

    product_id = r.json()["data"][0]["id"]

    payload = {
        "product_id": product_id,
    }

    r = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json=payload,
        headers=HEADERS,
        timeout=10,
    )

    assert r.status_code == 422
    assert "quantity" in r.text.lower()
