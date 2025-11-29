import unittest
from unittest.mock import Mock

class UserService:
    def __init__(self, db): self.db = db

    def get_user_name(self, user_id):
        user = self.db.get_user(user_id)
        return user["name"] if user and "name" in user else None

    def create_user(self, name):
        if not name or not name.strip(): raise ValueError("Invalid name")
        return self.db.insert_user({"name": name.strip()})

class TestUserService(unittest.TestCase):
    def test_get_user_name_found(self):
        mock_db = Mock()
        mock_db.get_user.return_value = {"id": 1, "name": "Alice"}
        self.assertEqual(UserService(mock_db).get_user_name(1), "Alice")

    def test_get_user_name_not_found(self):
        mock_db = Mock()
        mock_db.get_user.return_value = None
        self.assertIsNone(UserService(mock_db).get_user_name(99))

    def test_create_user_success(self):
        mock_db = Mock()
        mock_db.insert_user.return_value = {"id": 2, "name": "Bob"}
        result = UserService(mock_db).create_user("  Bob ")
        self.assertEqual(result["name"], "Bob")
        mock_db.insert_user.assert_called_once_with({"name": "Bob"})

    def test_create_user_invalid(self):
        mock_db = Mock()
        with self.assertRaises(ValueError): UserService(mock_db).create_user("  ")

if __name__ == "__main__":
    unittest.main(verbosity=2)
