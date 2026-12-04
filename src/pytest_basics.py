# Functions used to practise testing with pytest.


# Return the weather description based on temperature.
def get_weather(temp):
    if temp > 20:
        return "hot"
    else:
        return "cold"


# Return the sum of two numbers.
def add(a, b):
    return a + b


# Divide two numbers and raise an error when dividing by zero.
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# Check whether a number is prime.
def is_prime(n):
    # Numbers below 2 are not prime.
    if n < 2:
        return False

    # Check for divisors up to the square root of n.
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False

    return True
