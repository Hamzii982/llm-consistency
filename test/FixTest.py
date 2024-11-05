import unittest
import re
from unittest import TestCase

from src.fixes.Fix import Fix
from src.fixes.FixesFactory import FixesFactory
from src.fixes.executable.Create import Create
from src.fixes.InvalidFixError import InvalidFixError
from src.fixes.executable.ExecutableFix import ExecutableFix
from src.utils.CheckerUtils import same_fixes


class FixTest(TestCase):

    def setUp(self):
        self.factory = FixesFactory()

    def test_replace_invalid_range(self):
        self.assertRaises(InvalidFixError, self.factory.create, 5,
                          "replace \"for i in range(1, A)\" with \"for i in range(1, B + 1)\" because B > A", True)

    def test_replace_for_range(self):
        self.factory.create(5, "replace \"for i in range(1, A):\" with \"for i in range(1, B + 1):\" "
                               "because B > A", True)

    def test_replace_print(self):
        self.factory.create(15, "replace print(A) with print(B) because B is the output value", True)

    def test_replace_range(self):
        self.assertRaises(InvalidFixError, self.factory.create, 6,
                          "replace \"range(len(S)) with \"range(len(S) // 2) because "
                          "only half of the elements are relevant", True)

    def test_replace_conditional(self):
        self.factory.create(10, "replace \"c += b[i]\" with \"c += b[i] if i < m else \"\" because otherwise the array "
                                "index can be out of bounds", True)

    def test_replace_if_condition(self):
        self.factory.create(1, "replace 'if i < m:' with 'if i < n:' because the loop should be based on the length "
                               "of a", True)

    def test_replace_if_with_assignment(self):
        self.factory.create(6, 'replace "if a > b:" with "v = """ because we need to initialize the variable v before'
                               ' the loop.', True)

    def test_empty_replace(self):
        self.assertRaises(InvalidFixError, self.factory.create, 6, 'replace "print(a)" with "" because the debugging '
                                                                   'statement should be removed', True)

    def test_insert(self):
        fix: Fix = self.factory.create(12, 'create new line and add "                if i % 3 == 0: cnt += 1" because '
                                           'we need to check if the divisor is divisible by 3 and increment the count '
                                           'if it is.', True)
        self.assertIsInstance(fix, Create)
        self.assertEqual(len(fix.indentation), 16)

    def test_if_one_line(self):
        self.factory.create(1, "replace if b: with if b > a: print(\'b is greater than a\') because b cannot be zero",
                            True)

    def test_for_one_line(self):
        self.factory.create(11, "replace for i in range(10): with for i in range(10): print(\"Hello world\") "
                                "because debugging statements are useful", True)

    def test_add_multiple_lines(self):
        self.factory.create(2, "create new line and add \" for i in range(min(a, b)):\n v += S1[i] + S2[i]\" because"
                               " the sum has to be computed separately", True)

    def test_remove_import(self):
        self.assertRaises(InvalidFixError, self.factory.create, 1, "remove \"from math import sqrt\" because this "
                                                                   "module is not needed", True)

    def test_replace_no_change(self):
        self.assertRaises(InvalidFixError, self.factory.create, 14, "replace v = 0 with v = 0 because the "
                                                                    "initialization is correct", True)

    def test_function_call(self):
        self.factory.create(9, 'replace "k.append(c)" with "k.append(b)" because c > b', True)

    def test_equal_fixes(self):
        fix1: Fix = self.factory.create(9, 'replace "elif i != N // i and N // i % 3 == 0:" with '
                                           '"if i != N // i and N // i % 3 == 0:" because '
                                           'the condition is incorrect', True)
        fix2: Fix = self.factory.create(9, 'replace elif i != N // i and N // i % 3 == 0: with if '
                                           'i != N // i and N // i % 3 == 0: because the '
                                           'condition is incorrect', True)
        self.assertTrue(same_fixes([fix1], [fix2]))
        self.assertTrue(isinstance(fix1, ExecutableFix) and fix1.explanation == 'the condition is incorrect')

    def test_remove(self):
        self.factory.create(4, "remove entirely because it is not necessary to print the list 'a' "
                               "for debugging purposes.", True)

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
