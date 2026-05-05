import unittest
from validator import EmailValidator

class TestEmailValidator(unittest.TestCase):
    def setUp(self):
        self.validator = EmailValidator()

    def test_valid_emails(self):
        self.assertTrue(self.validator.validate("test@example.com"))
        self.assertTrue(self.validator.validate("user.name@domain.org"))
        self.assertTrue(self.validator.validate("hello-world@sub.domain.ru"))

    def test_invalid_emails(self):
        self.assertFalse(self.validator.validate("plainaddress"))
        self.assertFalse(self.validator.validate("@missing-local.com"))
        self.assertFalse(self.validator.validate("username@.com"))
        self.assertFalse(self.validator.validate("username@domain"))

    def test_non_string_input(self):
        self.assertFalse(self.validator.validate(None))
        self.assertFalse(self.validator.validate(123))

if __name__ == '__main__':
    unittest.main()