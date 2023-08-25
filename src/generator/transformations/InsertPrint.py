import ast
import copy
import os

from ast import Call, Name, Load, Expr, For, While, If, Return, Break, Continue

from sortedcontainers import SortedSet

from src.generator.transformations.Transformation import Transformation
from src.utils.FileUtils import get_parameters, get_functions, get_node, get_local_variables, get_indentation_level
from src.utils.ParentTransformer import ParentTransformer


class InsertPrint(Transformation):

    def __init__(self):
        self.program_ast = None        # will be set in apply
        self.node_with_parents = None  # will be set in apply (to keep track of variables' scopes)
        self.current_fun = None        # will be set in apply (to keep track of the current function)

    def insert_at_index(self, node, var_name, index, lineno, folder, file, orelse=False):
        print_stmt: Expr = Expr(value=Call(func=Name(id='print', ctx=Load()),
                                           args=[Name(id=var_name, ctx=Load())], keywords=[]))

        program_ast_copy = copy.deepcopy(self.program_ast)
        node_copy = get_node(program_ast_copy, node)
        if not orelse:
            node_copy.body.insert(index, print_stmt)
        elif isinstance(node_copy, If):
            node_copy.orelse.insert(index, print_stmt)
        # column numbers start at 1, there are 4 spaces per indentation level
        colno = 1 + 4 * get_indentation_level(program_ast_copy, print_stmt)

        with open(os.path.join(folder, file + str(index) + '.py'), 'w') as variant:
            variant.write(ast.unparse(program_ast_copy))
            variant.write('\n\n# Mutations: \n')
            # there is an additional empty line before a function defined in the class
            if get_node(self.node_with_parents, self.current_fun).parent is not None:
                lineno += 1
            variant.write('# Line ' + str(lineno) + ', column ' + str(colno) + ': inserted ' + ast.unparse(print_stmt))

    @staticmethod
    def is_exit_statement(stmt):
        return isinstance(stmt, Return) or isinstance(stmt, Break) or isinstance(stmt, Continue)

    def is_within_scope(self, local_var: Name, stmt: Expr or None, orelse=False) -> bool:
        if local_var.lineno < stmt.lineno:  # defined before usage
            if local_var.col_offset <= stmt.col_offset:  # defined within this or the outers scope
                parent = get_node(self.node_with_parents, local_var).parent
                if parent.lineno == parent.end_lineno or parent.end_lineno >= stmt.lineno:  # still in scope
                    return True
        return False

    def insert_all(self, start_node, body, var, folder, file, orelse=False, local_var=None):
        stmt = None
        index = 0
        for index, stmt in enumerate(body):
            if local_var is None or self.is_within_scope(local_var, stmt, orelse=orelse):
                self.insert_at_index(start_node, var, index, stmt.lineno, folder, file, orelse=orelse)
            if isinstance(stmt, For) or isinstance(stmt, While):
                self.insert_all(stmt, stmt.body, var, folder, file + str(index) + '_', local_var=local_var)
            elif isinstance(stmt, If):
                self.insert_all(stmt, stmt.body, var, folder, file + str(index) + '_', local_var=local_var)
                if len(stmt.orelse) > 0:
                    index += len(stmt.body)
                    self.insert_all(stmt, stmt.orelse, var, folder, file + str(index) + '_',
                                    orelse=True, local_var=local_var)
        if self.is_exit_statement(stmt):
            return
        if isinstance(stmt, If) and self.is_exit_statement(stmt.body[len(stmt.body) - 1]) and \
                len(stmt.orelse) > 0 and self.is_exit_statement(stmt.orelse[len(stmt.orelse) - 1]):
            return
        if local_var is None or (local_var is not None and self.is_within_scope(local_var, stmt, orelse=orelse)):
            index += 1
            self.insert_at_index(start_node, var, index, stmt.end_lineno + 1, folder, file)

    def insert_print(self, fun, var_name: str, folder: str, local_var: Name = None):
        file_name = 'buggy_print_' + var_name + '_'
        if local_var is not None:
            self.insert_all(fun, fun.body, var_name, folder, file_name, local_var=local_var)
        else:
            self.insert_all(fun, fun.body, var_name, folder, file_name)

    def apply(self, variants_folder: str, program_path: str):
        self.program_ast = ast.parse(open(program_path, 'r').read())
        self.node_with_parents = ParentTransformer().visit(self.program_ast)
        functions = get_functions(self.program_ast)  # user-defined methods
        for fun in functions:
            self.current_fun = fun
            parameters: SortedSet[str] = get_parameters(fun)
            for param in parameters:
                self.insert_print(fun, param, variants_folder)
            local_variables: SortedSet[Name] = get_local_variables(fun)
            for var in local_variables:
                self.insert_print(fun, var.id, variants_folder, local_var=var)
