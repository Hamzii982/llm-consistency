import unittest
from unittest import TestCase

from src.llm.InvalidFixError import InvalidFixError
from src.utils.ValidatorUtils import same_fixes
from src.validator.fixes.Fix import Fix


class FixTest(TestCase):

    def test_replace_invalid_range(self):
        self.assertRaises(InvalidFixError, Fix, 5, "replace \"for i in range(1, A)\" with \"for i in range(1, B + 1)\"")

    @staticmethod
    def test_replace_for_range():
        Fix(5, "replace \"for i in range(1, A):\" with \"for i in range(1, B + 1):\"")

    @staticmethod
    def test_replace_print():
        Fix(15, "replace print(A) with print(B)")

    def test_replace_range(self):
        self.assertRaises(InvalidFixError, Fix, 6, "replace \"range(len(S)) with \"range(len(S) // 2)")

    @staticmethod
    def test_add_if():
        Fix(10, "add \"if i < m:\" before \"c += b[i]\"")

    @staticmethod
    def test_replace_conditional():
        Fix(10, "replace \"c += b[i]\" with \"c += b[i] if i < m else \"\"")

    def test_remove_import(self):
        self.assertRaises(InvalidFixError, Fix, 1, "remove \"from math import sqrt\"")

    @staticmethod
    def test_function_call():
        Fix(9, 'replace "k.append(c)" with "k.append(b)')

    @staticmethod
    def test_outer_method_call():
        Fix(6, 'add return before check(s, si + 1, ri - 1)')

    def test_equal_fixes(self):
        self.assertTrue(same_fixes([Fix(9, 'replace "elif i != N // i and N // i % 3 == 0:" with "if i != N // i and '
                                           'N // i % 3 == 0:"')],
                                   [Fix(9, 'replace elif i != N // i and N // i % 3 == 0: with if i != N // i and '
                                           'N // i % 3 == 0:')]))

    def test_equivalent_fixes(self):
        self.assertTrue(same_fixes([Fix(6, 'add "return" before "check(s, si + 1, ri - 1)"')],
                                   [Fix(6, 'replace check(s, si + 1, ri - 1) with return check(s, si + 1, ri - 1)')]))


if __name__ == '__main__':
    unittest.main()
