import unittest
from person1 import extract_emails


class TestEmailExtractor(unittest.TestCase):

    def test_valid_emails(self):
        text = "ali@gmail.com and sara@yahoo.com"

        result = extract_emails(text)

        self.assertEqual(
            result,
            ["ali@gmail.com", "sara@yahoo.com"]
        )

    def test_invalid_emails(self):
        text = """
        ali@@test.com
        user@.com
        @example.com
        name@domain
        """

        result = extract_emails(text)

        self.assertEqual(result, [])

    def test_invalid_email_inside_text(self):
        text = "Wrong email: ali@@example.com"

        result = extract_emails(text)

        self.assertEqual(result, [])

    def test_invalid_email_dots(self):
        text = """
        ali..reza@gmail.com
        .ali@gmail.com
        ali.@gmail.com
        """

        result = extract_emails(text)

        self.assertEqual(result, [])

if __name__ == "__main__":
    unittest.main()