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


if __name__ == "__main__":
    unittest.main()