# A function is a block of reusable code that runs when called.
# Python uses indentation instead of curly braces to define code blocks.

# Create a function with a default parameter
def say_hello(name="Sam"):
    print(f"Hello {name}")


print("Function with a default argument:")
say_hello()

print("\nFunction with a custom argument:")
say_hello("John")


# Create a function that returns a value
def get_sum(num1, num2):
    total = num1 + num2
    return total


print("\nRegular function result:", get_sum(10, 3))


# A lambda function is a small anonymous function.
# It can take any number of arguments but contains only one expression.
# It is similar to a JavaScript arrow function.

lambda_sum = lambda num1, num2: num1 + num2

print("\nLambda function result:", lambda_sum(10, 3))
