import ast
from unittest import TestCase

from src.generator.transformations.InsertPrint import InsertPrint
from src.generator.transformations.InvalidTransformationError import InvalidTransformationError


class TransformationTest(TestCase):

    def test_insert_print_after_return(self):
        tran = InsertPrint()
        with open('files/fixed.py', 'r') as initial_program:
            self.assertRaises(InvalidTransformationError, tran.apply_to_program, initial_program.read(),
                              'files/buggy_print_a_5.py')

    def test_redundant_brackets(self):
        with open('files/fixed.py', 'r') as initial_program:
            parsed_program = ast.unparse(ast.parse(initial_program.read()))
            self.assertTrue('return(n)' not in parsed_program)