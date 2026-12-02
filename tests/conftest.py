import pytest, requests, sqlite3

BASE_URL = "https://api.practicesoftwaretesting.com"


@pytest.fixture
def cart():
    r = requests.post(
        f"{BASE_URL}/carts",
        timeout=10,
    )

    assert r.status_code == 201

    cart_id = r.json()["id"]

    yield cart_id

    r = requests.delete(
        f"{BASE_URL}/carts/{cart_id}",
        timeout=10,
    )

    assert r.status_code == 204

    # Verify the cart no longer exists
    r = requests.get(
        f"{BASE_URL}/carts/{cart_id}",
        timeout=10,
    )

    print("Cleanup verification:", r.status_code)

    assert r.status_code == 404


@pytest.fixture
def db():
    connection = sqlite3.connect("data/shop.db")

    yield connection

    connection.close()
