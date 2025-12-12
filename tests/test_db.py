from src.database.db import fetch_users

def test_fetch_users():
    users = fetch_users()
    assert isinstance(users, list)
# Database tests
