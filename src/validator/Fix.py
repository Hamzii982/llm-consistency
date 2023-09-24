import ast
from _ast import Return, Assign, AugAssign, Expr, Call, Attribute, Name

from src.llm.InvalidFixError import InvalidFixError


class Fix:
    def __init__(self, lineno: int, text: str):
        self.lineno = lineno
        self.syntax_error: str = ''
        matches, hint = self.check_grammar(text)
        if not matches:
            raise InvalidFixError(hint)
        self.text = text

    def __str__(self):
        return 'Line ' + str(self.lineno) + ': ' + self.text

    def __eq__(self, other):
        if isinstance(other, Fix):
            if self.lineno != other.lineno:
                return False
            return self.text.replace('\"', '') == other.text.replace('\"', '')
        return False

    def __hash__(self):
        return self.lineno.__hash__() + self.text.__hash__()

    def is_valid_statement(self, stmt: str) -> bool:
        self.syntax_error: str = ''
        statement_with_indentation = False
        if stmt.startswith('else') or stmt.startswith('elif'):
            return True
        if stmt.startswith('while') or stmt.startswith('for') or stmt.startswith('if') or \
                stmt.startswith('class') or stmt.startswith('def'):
            statement_with_indentation = True
        try:
            parsed_stmt = ast.parse(stmt)
            stmt_node = parsed_stmt.body[0]
        except IndentationError:  # if, while, for, class, def require an indentation block
            return statement_with_indentation
        except SyntaxError as e:
            self.syntax_error = e.msg
            return False
        except IndexError:  # this is just for debugging
            print(stmt)
            raise IndexError
        if isinstance(stmt_node, Return):
            return True
        if isinstance(stmt_node, Assign) or isinstance(stmt_node, AugAssign):
            return True
        if isinstance(stmt_node, Expr) and isinstance(stmt_node.value, Call):
            func = stmt_node.value.func
            if isinstance(func, Attribute):  # function call
                return True
            if isinstance(func, Name) and func.id == 'print' or len(stmt_node.value.args) > 1:
                return True
        return False

    @staticmethod
    def remove_quotes(llm_fix: str) -> str:
        fix = ''
        length = len(llm_fix)
        if '\"' in llm_fix:
            remove = True
            end = False
            i = 0
            while i < length - 1:
                if llm_fix[i] == '\"':
                    if llm_fix[i + 1] == '\"':
                        fix += '\"\"'
                        remove = False
                        i += 1
                        if i == length - 1:
                            end = True
                    elif i < length - 1 and llm_fix[i + 1] == ' ' and llm_fix[i + 2] == '\"':
                        fix += '\" \"'
                        remove = False
                        i += 2
                        if i == length - 1:
                            end = True
                    elif remove:
                        fix += ''
                        remove = True
                else:
                    fix += llm_fix[i]
                i += 1
            if not end and (llm_fix[-1] != '\"' or (llm_fix[-1] == '\"' and fix[-1] == '\"')):
                fix += llm_fix[-1]
        else:
            fix = llm_fix
        return fix

    def check_move(self, fix: str) -> (bool, str):
        move = fix.replace('move ', '')
        try:
            return self.check_keyword(move, 'inside', 'after move should follow a valid Python statement',
                                      'the position should be a valid Python statement')
        except ValueError:
            try:
                return self.check_keyword(move, 'outside', 'after move should follow a valid Python statement',
                                          'the position should be a valid Python statement')
            except ValueError:
                try:
                    return self.check_keyword(move, 'before', 'after move should follow a valid Python statement',
                                              'the position should be a valid Python statement')
                except ValueError:
                    try:
                        return self.check_keyword(move, 'after', 'after move should follow a valid Python statement',
                                                  'the position should be a valid Python statement')
                    except ValueError:
                        return False, 'maybe add \'before\' or \'after\'?'

    def check_keyword(self, fix: str, keyword: str, hint1: str, hint2: str = '') -> (bool, str):
        index = fix.index(keyword)
        stmt1 = fix[:index].rstrip()
        if not self.is_valid_statement(stmt1):
            if self.syntax_error != '':
                return False, self.syntax_error
            return False, hint1
        stmt2 = fix[index + len(keyword):].lstrip()
        if not self.is_valid_statement(stmt2):
            if self.syntax_error != '':
                return False, self.syntax_error
            return False, (hint2 if hint2 != '' else hint1)
        return True, ''

    def check_add(self, fix: str) -> (bool, str):
        addition = fix.replace('add ', '')
        try:
            return self.check_keyword(addition, 'before', 'after add should follow a valid Python statement',
                                      'the position should be a valid Python statement')
        except ValueError:
            try:
                return self.check_keyword(addition, 'after', 'after add should follow a valid Python statement',
                                          'the position should be a valid Python statement')
            except ValueError:
                return False, 'maybe add \'before\' or \'after\'?'

    def check_replace(self, fix: str) -> (bool, str):
        replacement = fix.replace('replace ', '')
        try:
            return self.check_keyword(replacement, 'with', 'maybe use \'change\' instead?')
        except ValueError:
            return False, 'maybe add \'with\'?'

    def check_change(self, fix: str) -> (bool, str):
        change = fix.replace('change ', '')
        try:
            index = change.index('into')
            exp1 = change[:index].rstrip()
            if self.is_valid_statement(exp1):  # exp1 is a statement, not an expression, so it should use 'replace'
                return False, 'maybe use \'replace\' instead?'
            exp2 = change[index + len('into'):].lstrip()
            if not self.is_valid_statement(exp2):
                return True, ''
            return False, 'maybe use \'replace\' instead?'
        except ValueError:
            return False, 'maybe add \'into\'?'

    def check_remove(self, fix: str) -> (bool, str):
        removal = fix.replace('remove ', '')
        if removal.startswith('#'):  # comment
            return False, 'comments should not be removed'
        if self.is_valid_statement(removal):
            return True, ''
        return False, 'after remove should follow a valid Python statement'

    def check_grammar(self, llm_fix: str) -> (bool, str):
        fix = self.remove_quotes(llm_fix)

        if fix.startswith('move'):
            return self.check_move(fix)
        if fix.startswith('add'):
            return self.check_add(fix)
        if fix.startswith('replace'):
            return self.check_replace(fix)
        if fix.startswith('change'):
            return self.check_change(fix)
        if fix.startswith('remove'):
            return self.check_remove(fix)
        if fix.startswith('insert'):
            return False, 'maybe use \'add\' instead?'
        return False, ''
