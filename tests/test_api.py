import requests


def test_get_products_returns_200_and_positive_total():
    r = requests.get(
        "https://api.practicesoftwaretesting.com/products",
        timeout=10,
    )

    assert r.status_code == 200

    data = r.json()

    assert data["total"] > 0


def test_first_product_details():
    r = requests.get(
        "https://api.practicesoftwaretesting.com/products",
        timeout=10,
    )

    assert r.status_code == 200

    data = r.json()
    first_product = data["data"][0]

    assert "name" in first_product
    assert "price" in first_product
