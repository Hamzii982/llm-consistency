import ast
import copy
import os
import re

from ast import Call, Name, Load, Expr, For, While, If, Return, Break, Continue
from typing import List

from sortedcontainers import SortedSet

from src.fixes.Remove import Remove
from src.generator.transformations.InvalidTransformationError import InvalidTransformationError
from src.generator.transformations.Print import Print
from src.generator.transformations.Transformation import Transformation
from src.generator.transformations.UnsupportedTransformationError import UnsupportedTransformationError
from src.utils.GeneratorUtils import get_parameters, get_functions, get_node, get_local_variables, \
    get_indentation_level, get_end_scope
from src.utils.ParentTransformer import ParentTransformer
from src.utils.CheckerUtils import as_comment
from src.fixes.Fix import Fix


class InsertPrint(Transformation):

    def name(self):
        return 'print'

    def description(self) -> str:
        return 'inserted print statements'

    @staticmethod
    def insert_at_index(program_ast, node, var_name, index, lineno, orelse=False) -> Print:
        print_stmt: Expr = Expr(value=Call(func=Name(id='print', ctx=Load()),
                                           args=[Name(id=var_name, ctx=Load())], keywords=[]))

        program_ast_copy = copy.deepcopy(program_ast)
        node_copy = get_node(program_ast_copy, node)
        if not orelse:
            node_copy.body.insert(index, print_stmt)
        elif isinstance(node_copy, If):
            node_copy.orelse.insert(index, print_stmt)
        # column numbers start at 1, there are 4 spaces per indentation level
        colno = 1 + 4 * get_indentation_level(program_ast_copy, print_stmt)

        return Print(ast.unparse(print_stmt), lineno, colno, program_ast_copy)

    @staticmethod
    def is_exit_statement(stmt):
        return isinstance(stmt, Return) or isinstance(stmt, Break) or isinstance(stmt, Continue)

    def exit_on_all_branches(self, stmt) -> bool:
        if isinstance(stmt, If):
            last_if_stmt = stmt.body[-1]
            if len(stmt.orelse) > 0:
                last_else_stmt = stmt.orelse[-1]
                if self.is_exit_statement(last_if_stmt) and self.is_exit_statement(last_else_stmt):
                    return True
                return self.exit_on_all_branches(last_if_stmt) and self.exit_on_all_branches(last_else_stmt)
        return False

    @staticmethod
    def is_within_scope(node_with_parents, local_var: Name, stmt: Expr or None) -> bool:
        if local_var.lineno < stmt.lineno:  # defined before usage
            if local_var.col_offset <= stmt.col_offset:  # defined within this or the outers scope
                parent = get_node(node_with_parents, local_var).parent
                if get_end_scope(parent) >= stmt.lineno:  # still in scope
                    return True
        return False

    def insert_all(self, program_ast, node_with_parents, start_node, body, var, folder, file, orelse=False,
                   local_var=None):
        stmt = None
        index = 0
        for index, stmt in enumerate(body):
            if local_var is None or self.is_within_scope(node_with_parents, local_var, stmt):
                inserted_print = self.insert_at_index(program_ast, start_node, var, index, stmt.lineno, orelse=orelse)
                self.to_file(os.path.join(folder, file + str(index) + '.py'), inserted_print.program_ast,
                             as_comment('Line ' + str(inserted_print.lineno) + ', column ' + str(inserted_print.colno) +
                                        ': inserted ' + inserted_print.stmt))
            if isinstance(stmt, For) or isinstance(stmt, While):
                self.insert_all(program_ast, node_with_parents, stmt, stmt.body, var, folder,
                                file + str(index) + '_', local_var=local_var)
            elif isinstance(stmt, If):
                self.insert_all(program_ast, node_with_parents, stmt, stmt.body, var, folder,
                                file + str(index) + '_', orelse=orelse, local_var=local_var)
                if len(stmt.orelse) > 0:
                    index += len(stmt.body)
                    self.insert_all(program_ast, node_with_parents, stmt, stmt.orelse, var, folder,
                                    file + str(index) + '_', orelse=True, local_var=local_var)
        if self.is_exit_statement(stmt):
            return
        if self.exit_on_all_branches(stmt):
            return
        if local_var is None or (local_var is not None and self.is_within_scope(node_with_parents, local_var, stmt)):
            index += 1
            inserted_print = self.insert_at_index(program_ast, start_node, var, index, stmt.end_lineno + 1)
            self.to_file(os.path.join(folder, file + str(index) + '.py'), inserted_print.program_ast,
                         as_comment('Line ' + str(inserted_print.lineno) + ', column ' + str(inserted_print.colno) +
                                    ': inserted ' + inserted_print.stmt))

    def insert_print(self, program_ast, node_with_parents, fun, var_name: str, folder: str, local_var: Name = None):
        file_name = 'buggy_print_' + var_name + '_'
        if local_var is not None:
            self.insert_all(program_ast, node_with_parents, fun, fun.body, var_name, folder, file_name,
                            local_var=local_var)
        else:
            self.insert_all(program_ast, node_with_parents, fun, fun.body, var_name, folder, file_name)

    def apply(self, variants_folder: str, program_path: str):
        program_ast = ast.parse(open(program_path, 'r').read())
        node_with_parents = ParentTransformer().visit(program_ast)
        functions = get_functions(program_ast)  # user-defined methods
        for fun in functions:
            parameters: SortedSet[str] = get_parameters(fun)
            for param in parameters:
                self.insert_print(program_ast, node_with_parents, fun, param, variants_folder)
            local_variables: SortedSet[Name] = get_local_variables(fun)
            for var in local_variables:
                self.insert_print(program_ast, node_with_parents, fun, var.id, variants_folder, local_var=var)

    def apply_to_program(self, initial_program: str, variant: str):
        line, column, change = self.get_changes(variant)

        matched = re.search(r"inserted (.*)", change)
        if not matched:
            raise UnsupportedTransformationError
        inserted_statement = matched.group(1)
        if not inserted_statement.startswith(self.name()):
            raise UnsupportedTransformationError

        program_lines = initial_program.split('\n')
        before = '\n'.join(program_lines[:line - 1]) + '\n'
        after = '\n'.join(program_lines[line - 1:])

        inserted_last = False
        if len(after) == 0:
            inserted_last = True
        for i in range(int((column - 1) / 4)):
            inserted_statement = '    ' + inserted_statement
        changed_program = before + inserted_statement + '\n' + after

        try:
            program_node = ast.parse(changed_program)  # check if the transformed program is syntactically correct
            if inserted_last:  # check if we didn't insert after an exit stmt (parse doesn't detect unreachable code)
                last_stmt = program_node.body[0].body[0].body[-2]  # module, class definition, function definition
                if self.is_exit_statement(last_stmt):
                    raise InvalidTransformationError
            return changed_program
        except (IndentationError, SyntaxError):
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
            if isinstance(fix.typ, Remove):
                if fix.typ.stmt == inserted_print.stmt and fix.lineno == inserted_print.lineno:
                    continue
            modified_fixes.append(fix)
        return modified_fixes

    def get_changes(self, variant_file: str) -> Print:
        mutation = self.get_mutation(variant_file)
        matched = re.search(r"# Line (\d+), column (\d+): inserted (.*)", mutation)
        return Print(matched.group(3), int(matched.group(1)), int(matched.group(2)))
