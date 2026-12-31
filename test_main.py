import unittest

from main import ENTRY, validate


class EntryTest(unittest.TestCase):
    def test_entry_length(self):
        self.assertEqual(len(ENTRY), 963)

    def test_validate_accepts_entry(self):
        self.assertTrue(validate(ENTRY))

    def test_validate_rejects_too_long(self):
        with self.assertRaises(ValueError):
            validate("x" * 1001)

    def test_validate_rejects_empty(self):
        with self.assertRaises(ValueError):
            validate("")

    def test_key_fragments_present(self):
        for fragment in (
            "Polite Soup",
            "Maple Counter",
            "WEAKEST BY PERCENT: toastie, 58.32%",
            "6 of 6 right before, 6 of 6 after",
            "Piece number 612",
        ):
            self.assertIn(fragment, ENTRY)


if __name__ == "__main__":
    unittest.main()
