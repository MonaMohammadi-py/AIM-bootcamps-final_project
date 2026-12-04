
import unittest
from person1 import extract_phones


class TestPhoneExtractor(unittest.TestCase):

    def test_valid_phones(self):
        text = "09123456789 and +989351234567 and 021-12345678"

        result = extract_phones(text)

        self.assertEqual(
            result,
            ["09123456789", "+989351234567", "021-12345678"]
        )

    def test_other_phone_formats(self):
        text = """
        (021) 12345678
        989123456789+
        021 12345678
        """

        result = extract_phones(text)

        self.assertEqual(
            result,
            ["(021) 12345678", "989123456789+", "021 12345678"]
        )

    def test_invalid_phones(self):
        text = "2015 and 8:00 and 16:00 and 0912345"

        result = extract_phones(text)

        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
