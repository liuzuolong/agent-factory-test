import unittest

from workflow_config_probe import is_even


class IsEvenTests(unittest.TestCase):
    def test_zero_is_even(self):
        self.assertIs(is_even(0), True)

    def test_positive_odd_integer_is_not_even(self):
        self.assertIs(is_even(3), False)

    def test_negative_even_integer_is_even(self):
        self.assertIs(is_even(-4), True)
