# Pytest basics: assertions, exception testing and parameterized testing.

import pytest
from pytest_basics import get_weather, add, divide, is_prime


# Writing your first test and assertion.
# Verify the behaviour at and above the temperature boundary.
def test_get_weather():
    assert get_weather(21) == "hot"
    assert get_weather(20) == "cold"


# More assertions.
# Verify addition using positive, negative and zero values.
# Custom messages help explain assertion failures.
def test_add():
    assert add(2, 3) == 5, "2 + 3 should be 5"
    assert add(-1, 1) == 0, "-1 + 1 should be 0"
    assert add(0, 0) == 0, "0 + 0 should be 0"


# Exception testing.
# Verify that dividing by zero raises the expected error.
def test_divide():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)


# Parameterized testing.
# Run the same test with multiple inputs and expected results.
@pytest.mark.parametrize(
    "num, expected",
    [
        (1, False),
        (2, True),
        (3, True),
        (4, False),
        (17, True),
        (18, False),
        (19, True),
        (25, False),
    ],
)
def test_is_prime(num, expected):
    assert is_prime(num) == expected
