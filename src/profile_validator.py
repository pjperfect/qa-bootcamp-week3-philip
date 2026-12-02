# Profile Validator
# Demonstrates handling missing dictionary keys safely.

# Scenario 1: Notifications enabled.
user1 = {
    "id": 1,
    "username": "John",
    "settings": {
        "notifications": True,
    },
}

# Scenario 2: Settings missing.
user2 = {
    "id": 2,
    "username": "Jane",
}

# Scenario 3: Settings present, notifications missing.
user3 = {
    "id": 3,
    "username": "Doe",
    "settings": {},
}

# Returns the notifications value, or False if settings or notifications is missing.
def is_notified(user):
    settings = user.get("settings", {})
    return settings.get("notifications", False)

# Verify all three scenarios.
print(user1["username"], is_notified(user1))
print(user2["username"], is_notified(user2))
print(user3["username"], is_notified(user3))
