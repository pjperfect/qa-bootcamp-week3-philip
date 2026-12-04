import pytest, requests

BASE_URL = "https://api.practicesoftwaretesting.com"
HEADERS = {"Accept": "application/json"}


@pytest.mark.parametrize(
    "new_quantity, expected_status",
    [
        (2, 200),
        (0, 422),
        (-1, 422),
        (100, 422),
        (None, 422),
        ("hello", 422),
    ],
    ids=[
        "valid_quantity",
        "zero_quantity",
        "negative_quantity",
        "quantity_100",
        "null_quantity",
        "string_quantity",
    ],
)
def test_update_product_quantity(cart, new_quantity, expected_status):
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
        headers=HEADERS,
        timeout=10,
    )

    assert r.status_code == 200

    item = r.json()["cart_items"][0]

    assert item["product_id"] == product_id
    assert item["quantity"] == 1

    payload = {
        "product_id": product_id,
        "quantity": new_quantity,
    }

    r = requests.put(
        f"{BASE_URL}/carts/{cart}/product/quantity",
        json=payload,
        headers=HEADERS,
        timeout=10,
    )

    assert r.status_code == expected_status

    r = requests.get(
        f"{BASE_URL}/carts/{cart}",
        headers=HEADERS,
        timeout=10,
    )

    assert r.status_code == 200

    item = r.json()["cart_items"][0]

    assert item["product_id"] == product_id

    if expected_status == 200:
        assert item["quantity"] == new_quantity
    else:
        assert item["quantity"] == 1


def test_delete_product_from_cart(cart):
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
        headers=HEADERS,
        json=payload,
        timeout=10,
    )

    assert r.status_code == 200

    r = requests.get(
        f"{BASE_URL}/carts/{cart}",
        headers=HEADERS,
        timeout=10,
    )

    assert r.status_code == 200
    assert r.json()["cart_items"][0]["product_id"] == product_id

    r = requests.delete(
        f"{BASE_URL}/carts/{cart}/product/{product_id}",
        headers=HEADERS,
        timeout=10,
    )

    assert r.status_code == 204

    r = requests.get(
        f"{BASE_URL}/carts/{cart}",
        headers=HEADERS,
        timeout=10,
    )

    assert r.status_code == 200
    assert len(r.json()["cart_items"]) == 0
