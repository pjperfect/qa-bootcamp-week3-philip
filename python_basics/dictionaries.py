# A dictionary is an ordered, mutable collection of key-value pairs.
# Keys must be unique, but values can be duplicated.

# Create a dictionary
person = {
    "first_name": "John",
    "last_name": "Doe",
    "age": 30,
}

print("Dictionary:", person)
print("Data type:", type(person))

# Create a dictionary using the dict() constructor
# person2 = dict(
#     first_name="Sara",
#     last_name="Williams",
# )

# Access values
print("\nFirst name:", person["first_name"])
print("Last name:", person.get("last_name"))

# Add a key-value pair
person["phone"] = "0700 000000"
print("\nAfter adding phone:", person)

# Get dictionary keys
print("\nDictionary keys:", person.keys())

# Get dictionary items (key-value pairs)
print("Dictionary items:", person.items())

# Get dictionary values
print("Dictionary values:", person.values())

# Copy a dictionary
person2 = person.copy()
person2["city"] = "Nairobi"

print("\nCopied dictionary:", person2)

# Remove items
del person["age"]
person.pop("phone")

print("\nAfter removing age and phone:", person)

# Clear all items
person.clear()

print("\nCleared dictionary:", person)

# Get the number of items
print("Length of person2:", len(person2))

# Create a list of dictionaries
people = [
    {
        "name": "Martha",
        "age": 30,
    },
    {
        "name": "Kevin",
        "age": 25,
    },
]

print("\nList of dictionaries:", people)

# Access a value from the second dictionary
print("Second person's name:", people[1]["name"])
