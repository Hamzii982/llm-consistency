import unittest
import re
from unittest import TestCase

from src.fixes.FixesFactory import FixesFactory
from src.fixes.InvalidFixError import InvalidFixError
from src.utils.CheckerUtils import same_fixes


class FixTest(TestCase):

    def setUp(self):
        self.factory = FixesFactory()

    def test_replace_invalid_range(self):
        self.assertRaises(InvalidFixError, self.factory.create, 5,
                          "replace \"for i in range(1, A)\" with \"for i in range(1, B + 1)\"", True)

    def test_replace_for_range(self):
        self.factory.create(5, "replace \"for i in range(1, A):\" with \"for i in range(1, B + 1):\"", True)

    def test_replace_print(self):
        self.factory.create(15, "replace print(A) with print(B)", True)

    def test_replace_range(self):
        self.assertRaises(InvalidFixError, self.factory.create, 6,
                          "replace \"range(len(S)) with \"range(len(S) // 2)", True)

    def test_add_if(self):
        self.factory.create(10, "add \"if i < m:\" before \"c += b[i]\"", True)

    def test_replace_conditional(self):
        self.factory.create(10, "replace \"c += b[i]\" with \"c += b[i] if i < m else \"\"", True)

    def test_remove_import(self):
        self.assertRaises(InvalidFixError, self.factory.create, 1, "remove \"from math import sqrt\"", True)

    def test_function_call(self):
        self.factory.create(9, 'replace "k.append(c)" with "k.append(b)', True)

    def test_outer_method_call(self):
        self.factory.create(6, 'add return before check(s, si + 1, ri - 1)', True)

    def test_equal_fixes(self):
        self.assertTrue(same_fixes([self.factory.create(9, 'replace "elif i != N // i and N // i % 3 == 0:" with '
                                                           '"if i != N // i and N // i % 3 == 0:"', True)],
                                   [self.factory.create(9, 'replace elif i != N // i and N // i % 3 == 0: with if '
                                                           'i != N // i and N // i % 3 == 0:', True)], True))

    def test_equivalent_fixes(self):
        self.assertTrue(same_fixes([self.factory.create(6, 'add "return" before "check(s, si + 1, ri - 1)"', True)],
                                   [self.factory.create(6, 'replace check(s, si + 1, ri - 1) with return check(s, '
                                                           'si + 1, ri - 1)', True)], True))

    def test_keep_import(self):
        with open('files/problem_5_prog_3_buggy.py', 'r') as program_file:
            program = program_file.read()
            matched = re.search(r"from [a-zA-Z]+ import", program)
            self.assertTrue(matched)
            index = matched.start()
            program = program[index:]
            self.assertTrue('import' in program)


if __name__ == '__main__':
    unittest.main()
