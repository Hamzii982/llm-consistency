import unittest
from unittest import TestCase

from src.llm.InvalidFixError import InvalidFixError
from src.validator.Fix import Fix


class FixTest(TestCase):

    def test_replace_invalid_range(self):
        self.assertRaises(InvalidFixError, Fix, 5, "replace \"for i in range(1, A)\" with \"for i in range(1, B + 1)\"")

    @staticmethod
    def test_replace_range():
        Fix(5, "replace \"for i in range(1, A):\" with \"for i in range(1, B + 1):\"")

    @staticmethod
    def test_add_if():
        Fix(10, "add \"if i < m:\" before \"c += b[i]\"")

    def test_remove_import(self):
        self.assertRaises(InvalidFixError, Fix, 1, "remove \"from math import sqrt\"")


if __name__ == '__main__':
    unittest.main()
