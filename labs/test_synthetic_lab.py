"""New AI-assisted offline synthetic regression example; not recovered research evidence."""
import unittest


def validate_profile(record):
    if set(record) != {"display_name"}:
        raise ValueError("unexpected fields")
    name = record["display_name"]
    if not isinstance(name, str) or not 1 <= len(name.strip()) <= 50:
        raise ValueError("invalid display name")
    return {"display_name": name.strip()}

class Tests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(validate_profile({"display_name":" Alice "}),{"display_name":"Alice"})
    def test_privilege_field_rejected(self):
        with self.assertRaises(ValueError):
            validate_profile({"display_name":"Alice","role":"admin"})
    def test_length(self):
        for value in (""," "*5,"x"*51,None):
            with self.assertRaises(ValueError):
                validate_profile({"display_name":value})

if __name__ == "__main__":
    unittest.main()
