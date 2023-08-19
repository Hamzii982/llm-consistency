import ast
import copy
import os

from ast import Call, Name, Load, Expr, For, While, If, Return, Break, Continue
from src.generator.transformations.Transformation import Transformation
from src.utils.FileUtils import get_solution_class, get_parameters, get_functions, get_node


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

    def insert_everywhere(self, program_ast, start_node, body, print_stmt, folder: str, file_name: str, orelse=False):
        stmt = None
        index = 0
        for index, stmt in enumerate(body):
            self.insert_at_index(program_ast, start_node, print_stmt, index, folder, file_name, orelse=orelse)
            if isinstance(stmt, For) or isinstance(stmt, While):
                self.insert_everywhere(program_ast, stmt, stmt.body, print_stmt, folder, file_name + str(index) + '_')
            elif isinstance(stmt, If):
                self.insert_everywhere(program_ast, stmt, stmt.body, print_stmt, folder, file_name + str(index) + '_')
                if len(stmt.orelse) > 0:
                    index += len(stmt.body)
                    self.insert_everywhere(program_ast, stmt, stmt.orelse, print_stmt, folder,
                                            file_name + str(index) + '_', orelse=True)
        if self.is_exit_statement(stmt):
            return
        if isinstance(stmt, If) and self.is_exit_statement(stmt.body[len(stmt.body) - 1]) and \
                len(stmt.orelse) > 0 and self.is_exit_statement(stmt.orelse[len(stmt.orelse) - 1]):
            return
        index += 1
        self.insert_at_index(program_ast, start_node, print_stmt, index, folder, file_name)

    def apply(self, variants_folder: str, program_path: str):
        program_ast = ast.parse(open(program_path, 'r').read())
        solution_class = get_solution_class(program_ast)
        functions = get_functions(solution_class)  # user-defined methods
        for fun in functions:
            parameters = get_parameters(fun)
            for param in parameters:
                print_stmt: Expr = Expr(value=Call(func=Name(id='print', ctx=Load()),
                                                   args=[Name(id=param, ctx=Load())], keywords=[]))
                variant_file_name = 'buggy_print_' + param + '_'
                self.insert_everywhere(program_ast, fun, fun.body, print_stmt, variants_folder, variant_file_name)
