import ast
import copy
import os
import re

from ast import Call, Name, Load, Expr, For, While, If, Return, Break, Continue
from typing import List, Optional

from sortedcontainers import SortedSet

from src.fixes.executable.Remove import Remove
from src.generator.transformations.InvalidTransformationError import InvalidTransformationError
from src.generator.transformations.Print import Print
from src.generator.transformations.Transformation import Transformation
from src.generator.transformations.UnsupportedTransformationError import UnsupportedTransformationError
from src.utils.GeneratorUtils import get_parameters, get_functions, get_node, get_local_variables, \
    get_indentation_level, get_end_scope
from src.utils.ParentTransformer import ParentTransformer
from src.utils.CheckerUtils import as_comment
from src.fixes.Fix import Fix
from src.utils.RunnerUtils import is_test_driver


class VariableRenaming(Transformation):

    def name(self) -> str:
        return 'variable_renaming'

    def description(self) -> str:
        return 'variable renaming transformation'

    @staticmethod
    def is_exit_statement(stmt):
        return isinstance(stmt, Break) or isinstance(stmt, Continue)
    
    def rename_function_args(self, node, var):
        """Rename function arguments."""
        if isinstance(node, ast.FunctionDef):
            for param in node.args.args:
                if param.arg == var:
                    param.arg = 'renamed_' + var
        return node

    def rename_assign_targets(self, node, var):
        """Rename variables in assignment targets."""
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == var:
                    target.id = 'renamed_' + var
        return node

    def rename_assign_values(self, node, var):
        """Rename variables in assignment values."""
        if isinstance(node, ast.Name) and node.id == var:
            node.id = 'renamed_' + var
        if isinstance(node, ast.Assign):
            if isinstance(node.value, ast.Name) and node.value.id == var:
                node.value.id = 'renamed_' + var
            elif isinstance(node.value, ast.BinOp):
                if isinstance(node.value.left, ast.Name) and node.value.left.id == var:
                    node.value.left.id = 'renamed_' + var
                if isinstance(node.value.right, ast.Name) and node.value.right.id == var:
                    node.value.right.id = 'renamed_' + var
            elif isinstance(node.value, ast.List):
                for elt in node.value.elts:
                    if isinstance(elt, ast.Name) and elt.id == var:
                        elt.id = 'renamed_' + var
            elif isinstance(node.value, ast.Call):
                for arg in node.value.args:
                    if isinstance(arg, ast.Name) and arg.id == var:
                        arg.id = 'renamed_' + var
        return node

    def rename_loop_variables(self, node, var):
        """Rename variables in For and While loops."""
        if isinstance(node, ast.For):
            for body_stmt in node.body:
                self.rename_all_nodes(body_stmt, var)
        elif isinstance(node, ast.While):
            if isinstance(node.test, ast.Compare):
                for left in [node.test.left] + node.test.comparators:
                    self.rename_all_nodes(left, var)
            for body_stmt in node.body:
                self.rename_all_nodes(body_stmt, var)
        return node

    def rename_if_variables(self, node, var):
        """Rename variables in If conditions and bodies."""
        if isinstance(node, ast.If):
            if isinstance(node.test, ast.Compare):
                for left in [node.test.left] + node.test.comparators:
                    self.rename_all_nodes(left, var)
            for body_stmt in node.body:
                self.rename_all_nodes(body_stmt, var)
            for orelse_stmt in node.orelse:
                self.rename_all_nodes(orelse_stmt, var)
        return node

    def rename_return_values(self, node, var):
        """Rename variables in Return statements."""
        if isinstance(node, ast.Return):
            if isinstance(node.value, ast.Name) and node.value.id == var:
                node.value.id = 'renamed_' + var
            else:
                self.rename_all_nodes(node.value, var)
        return node

    def rename_all_nodes(self, node, var):
        """Apply renaming to all relevant node types."""
        self.rename_function_args(node, var)
        self.rename_assign_targets(node, var)
        self.rename_assign_values(node, var)
        self.rename_loop_variables(node, var)
        self.rename_if_variables(node, var)
        self.rename_return_values(node, var)
        if hasattr(node, '_fields'):
            for child in ast.iter_child_nodes(node):
                self.rename_all_nodes(child, var)

    def rename_all(self, program_ast, node_with_parents, start_node, body, var, folder, file, orelse=False,
                   local_var: Optional[Name] = None):
        """Rename variables in the provided AST."""
        renamed_program_ast = copy.deepcopy(program_ast)
        node_copy = get_node(renamed_program_ast, start_node)  # Locate node

        # Start renaming process
        self.rename_all_nodes(node_copy, var)

        # Write the modified AST to a file
        self.to_file(os.path.join(folder, file + '.py'), renamed_program_ast,
                     as_comment('Renamed ' + var + ' to renamed_' + var))

    def variable_rename(self, program_ast, node_with_parents, fun, var_name: str, folder: str,
                     local_var: Optional[Name] = None):
        file_name = 'buggy_renamed_' + var_name
        if local_var is not None:
            self.rename_all(program_ast, node_with_parents, fun, fun.body, var_name, folder, file_name,
                            local_var=local_var)
        else:
            self.rename_all(program_ast, node_with_parents, fun, fun.body, var_name, folder, file_name)

    def apply(self, variants_folder: str, program_path: str):
        program_ast = ast.parse(open(program_path, 'r').read())
        node_with_parents = ParentTransformer().visit(program_ast)
        functions = get_functions(program_ast)  # user-defined methods
        for fun in functions:
            parameters: SortedSet[str] = get_parameters(fun)
            for param in parameters:
                self.variable_rename(program_ast, node_with_parents, fun, param, variants_folder)
            local_variables: SortedSet[Name] = get_local_variables(fun)
            for var in local_variables:
                self.variable_rename(program_ast, node_with_parents, fun, var.id, variants_folder, local_var=var)

    def apply_to_program(self, initial_program: str, variant: str):
        rename_var = self.get_changes(variant)

        if not rename_var.stmt.startswith(self.name()):
            raise UnsupportedTransformationError

        program_lines = initial_program.split('\n')
        before = '\n'.join(program_lines[:rename_var.lineno - 1]) + '\n'
        after = '\n'.join(program_lines[rename_var.lineno - 1:])

        inserted_last = False
        if len(after) == 0 or is_test_driver(after):
            inserted_last = True
        changed_program = before + rename_var.format() + '\n' + after

        try:
            program_node = ast.parse(changed_program)  # check if the transformed program is syntactically correct
            if inserted_last:  # check if we didn't insert after an exit stmt (parse doesn't detect unreachable code)
                last_stmt = program_node.body[0].body[0].body[-2]  # module, class definition, function definition
                if self.is_exit_statement(last_stmt):
                    raise InvalidTransformationError
            return changed_program
        except (IndentationError, SyntaxError, AttributeError):
            raise InvalidTransformationError
        
    def apply_to_initial_fixes(self, fixes: List[Fix], variant: str, explanation) -> List[Fix]:
        if self.description() in explanation:  # the LLM removed the print, so the fixes remain the same
            return fixes
        inserted_print: Print = self.get_changes(variant)
        fixes_copy = copy.deepcopy(fixes)
        for fix in fixes_copy:
            if inserted_print.lineno <= fix.lineno:
                fix.lineno += 1
        return fixes_copy

    def apply_to_mutated_fixes(self, fixes: List[Fix], variant: str, explanation) -> List[Fix]:
        if self.description() not in explanation:  # the LLM did not remove the print, so the fixes remain the same
            return fixes
        inserted_print: Print = self.get_changes(variant)
        modified_fixes: List[Fix] = []
        for fix in fixes:
            if isinstance(fix, Remove):
                if fix.text == inserted_print.stmt and fix.lineno == inserted_print.lineno:
                    continue
            modified_fixes.append(fix)
        return modified_fixes


    def get_changes(self, variant_file: str) -> Print:
        mutation = self.get_mutation(variant_file)
        matched = re.search(r"# Renamed (\d+) to (\d+)", mutation)
        return Print(matched.group(3), int(matched.group(1)), int(matched.group(2)))
