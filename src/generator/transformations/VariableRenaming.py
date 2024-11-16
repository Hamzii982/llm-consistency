import ast
import copy
import os
import re
from ast import Name, Load, Store
from typing import List, Optional

from src.generator.transformations.Transformation import Transformation
from src.utils.GeneratorUtils import get_functions, get_parameters, get_local_variables
from src.utils.ParentTransformer import ParentTransformer
from src.fixes.Fix import Fix


class VariableRenaming(Transformation):

    def name(self) -> str:
        return 'variable_renaming'

    def description(self) -> str:
        return 'variable renaming transformation'

    def rename_variable_in_node(self, node: ast.AST, old_name: str, new_name: str) -> ast.AST:
        """Recursively rename variables in the given AST node."""
        if isinstance(node, Name):
            if node.id == old_name:
                node.id = new_name  # Rename the variable
        return node

    def apply_variable_rename(self, program_ast, old_name: str, new_name: str):
        """Apply the variable renaming to the entire AST."""
        # Visit and modify every node in the AST
        for node in ast.walk(program_ast):
            self.rename_variable_in_node(node, old_name, new_name)

    def apply(self, variants_folder: str, program_path: str, rename_map: dict):
        """
        Apply variable renaming transformation to the program.
        
        `rename_map`: A dictionary where keys are old variable names and values are new variable names.
        """
        # Read and parse the program
        with open(program_path, 'r') as file:
            program_code = file.read()
        program_ast = ast.parse(program_code)
        
        # Copy the AST to avoid modifying the original one
        program_ast_copy = copy.deepcopy(program_ast)

        # Apply renaming transformation for each variable in the rename_map
        for old_name, new_name in rename_map.items():
            self.apply_variable_rename(program_ast_copy, old_name, new_name)

        # Save the transformed program to a file
        transformed_code = ast.unparse(program_ast_copy)  # Convert AST back to code
        self.to_file(os.path.join(variants_folder, 'renamed_program.py'), transformed_code)

    def apply_to_program(self, initial_program: str, variant: str, rename_map: dict) -> str:
        """
        Apply renaming to a program's initial code and return the transformed code as a string.
        """
        program_ast = ast.parse(initial_program)
        program_ast_copy = copy.deepcopy(program_ast)

        # Apply renaming
        for old_name, new_name in rename_map.items():
            self.apply_variable_rename(program_ast_copy, old_name, new_name)

        # Convert back to code
        transformed_code = ast.unparse(program_ast_copy)
        return transformed_code

    def apply_to_initial_fixes(self, fixes: List[Fix], variant: str, explanation: str) -> List[Fix]:
        """
        Apply renaming to the initial fixes.
        This method could update the line numbers or variable names inside the fixes.
        """
        modified_fixes = []
        for fix in fixes:
            # For each fix, check if it refers to a variable that has been renamed
            if isinstance(fix, Fix):
                for old_name, new_name in rename_map.items():
                    if fix.text and old_name in fix.text:
                        fix.text = fix.text.replace(old_name, new_name)  # Update the fix text
                        fix.lineno = self.adjust_line_for_rename(fix.lineno, old_name, new_name)
                modified_fixes.append(fix)

        return modified_fixes

    def apply_to_mutated_fixes(self, fixes: List[Fix], variant: str, explanation: str) -> List[Fix]:
        """
        Apply renaming to the mutated fixes.
        This method handles the renaming of fixes after mutation.
        """
        modified_fixes: List[Fix] = []
        for fix in fixes:
            # For each fix, check if it refers to a renamed variable
            if isinstance(fix, Fix):
                for old_name, new_name in rename_map.items():
                    if fix.text and old_name in fix.text:
                        fix.text = fix.text.replace(old_name, new_name)
                        fix.lineno = self.adjust_line_for_rename(fix.lineno, old_name, new_name)
                modified_fixes.append(fix)

        return modified_fixes

    def adjust_line_for_rename(self, lineno: int, old_name: str, new_name: str) -> int:
        """
        Adjust line numbers for renaming if needed (e.g., if variable name appears in comments or docstrings).
        This is optional and depends on your specific needs.
        """
        return lineno  # For now, we don't modify line numbers after renaming variables.

    def get_changes(self, variant_file: str) -> str:
        # This method would typically return the changes in a format compatible with your system
        # For example, after renaming variables, it could return the modified code as a string
        with open(variant_file, 'r') as file:
            mutated_code = file.read()
        return mutated_code
