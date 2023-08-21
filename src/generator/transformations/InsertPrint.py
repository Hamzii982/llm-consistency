import ast
import copy
import os

from ast import Call, Name, Load, Expr, For, While, If, Return, Break, Continue

from sortedcontainers import SortedSet

from src.generator.transformations.Transformation import Transformation
from src.utils.FileUtils import get_solution_class, get_parameters, get_functions, get_node, get_local_variables


class InsertPrint(Transformation):

    @staticmethod
    def insert_at_index(program_ast, node, print_stmt, index: int, folder: str, file_name: str, orelse=False):
        program_ast_copy = copy.deepcopy(program_ast)
        node_copy = get_node(program_ast_copy, node)
        if not orelse:
            node_copy.body.insert(index, print_stmt)
        elif isinstance(node_copy, If):
            node_copy.orelse.insert(index, print_stmt)
        with open(os.path.join(folder, file_name + str(index) + '.py'), 'w') as variant:
            variant.write(ast.unparse(program_ast_copy))

    @staticmethod
    def is_exit_statement(stmt):
        return isinstance(stmt, Return) or isinstance(stmt, Break) or isinstance(stmt, Continue)

    @staticmethod
    def is_within_scope(local_var: Name, stmt: Expr or None) -> bool:
        if local_var.lineno < stmt.lineno:  # defined before usage
            if local_var.col_offset <= stmt.col_offset:  # defined within this or the outer scope
                return True
        return False

    def insert_everywhere(self, program_ast, start_node, body, print_stmt: Expr, folder: str, file_name: str,
                          orelse: bool = False, local_var: Name = None):
        stmt = None
        index = 0
        for index, stmt in enumerate(body):
            if local_var is None or (local_var is not None and self.is_within_scope(local_var, stmt)):
                self.insert_at_index(program_ast, start_node, print_stmt, index, folder, file_name, orelse=orelse)
            if isinstance(stmt, For) or isinstance(stmt, While):
                self.insert_everywhere(program_ast, stmt, stmt.body, print_stmt, folder, file_name + str(index) + '_',
                                       local_var=local_var)
            elif isinstance(stmt, If):
                self.insert_everywhere(program_ast, stmt, stmt.body, print_stmt, folder, file_name + str(index) + '_',
                                       local_var=local_var)
                if len(stmt.orelse) > 0:
                    index += len(stmt.body)
                    self.insert_everywhere(program_ast, stmt, stmt.orelse, print_stmt, folder,
                                           file_name + str(index) + '_', orelse=True, local_var=local_var)
        if self.is_exit_statement(stmt):
            return
        if isinstance(stmt, If) and self.is_exit_statement(stmt.body[len(stmt.body) - 1]) and \
                len(stmt.orelse) > 0 and self.is_exit_statement(stmt.orelse[len(stmt.orelse) - 1]):
            return
        if local_var is None or (local_var is not None and self.is_within_scope(local_var, stmt)):
            index += 1
            self.insert_at_index(program_ast, start_node, print_stmt, index, folder, file_name)

    def insert_print(self, program_ast, fun, var_name: str, folder: str, local_var: Name = None):
        print_stmt: Expr = Expr(value=Call(func=Name(id='print', ctx=Load()),
                                           args=[Name(id=var_name, ctx=Load())], keywords=[]))
        file_name = 'buggy_print_' + var_name + '_'
        if local_var is not None:
            self.insert_everywhere(program_ast, fun, fun.body, print_stmt, folder, file_name, local_var=local_var)
        else:
            self.insert_everywhere(program_ast, fun, fun.body, print_stmt, folder, file_name)

    def apply(self, variants_folder: str, program_path: str):
        program_ast = ast.parse(open(program_path, 'r').read())
        solution_class = get_solution_class(program_ast)
        functions = get_functions(solution_class)  # user-defined methods
        for fun in functions:
            parameters: SortedSet[str] = get_parameters(fun)
            for param in parameters:
                self.insert_print(program_ast, fun, param, variants_folder)
            local_variables: SortedSet[Name] = get_local_variables(fun)
            for var in local_variables:
                self.insert_print(program_ast, fun, var.id, variants_folder, local_var=var)
