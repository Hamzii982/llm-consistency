import ast
from _ast import Return, Assign, AugAssign, Expr, Call, Attribute, Name

from src.fixes.Add import Add
from src.fixes.Change import Change
from src.fixes.Fix import Fix
from src.fixes.FixType import FixType
from src.fixes.Keyword import Keyword
from src.fixes.Move import Move
from src.fixes.Remove import Remove
from src.fixes.Replace import Replace
from src.fixes.InvalidFixError import InvalidFixError


class FixesFactory:

    def __init__(self):
        self.syntax_error: str = ''

    def create(self, lineno: int, text: str, check: bool) -> Fix:
        if check:
            self.syntax_error: str = ''
            fix, hint = self.check_grammar(lineno, text)
            if fix is None:
                raise InvalidFixError(hint)
            return fix
        return Fix(lineno, text)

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
        except IndexError:
            return False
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

    def check_move(self, lineno: int, fix: str) -> (Fix | None, str):
        move = fix.replace('move ', '')
        try:
            return self.check_stmts(lineno, fix, FixType.MOVE, move, Keyword.INSIDE,
                                    'after move should follow a valid Python statement',
                                    'the position should be a valid Python statement')
        except ValueError:
            try:
                return self.check_stmts(lineno, fix, FixType.MOVE, move, Keyword.OUTSIDE,
                                        'after move should follow a valid Python statement',
                                        'the position should be a valid Python statement')
            except ValueError:
                try:
                    return self.check_stmts(lineno, fix, FixType.MOVE, move, Keyword.BEFORE,
                                            'after move should follow a valid Python statement',
                                            'the position should be a valid Python statement')
                except ValueError:
                    try:
                        return self.check_stmts(lineno, fix, FixType.MOVE, move, Keyword.AFTER,
                                                'after move should follow a valid Python statement',
                                                'the position should be a valid Python statement')
                    except ValueError:
                        return None, 'maybe add \'before\' or \'after\'?'

    @staticmethod
    def create_fix_with_type(lineno: int, fix: str, typ: FixType, stmt1: str, keyword: Keyword, stmt2: str) -> \
            Fix | None:
        match typ:
            case FixType.ADD:
                return Add(lineno, fix, stmt1, keyword, stmt2)
            case FixType.REPLACE:
                return Replace(lineno, fix, stmt1, stmt2)
            case FixType.MOVE:
                return Move(lineno, fix, stmt1, keyword, stmt2)
        return None

    def check_stmts(self, lineno: int, original_fix: str, typ: FixType, fix: str, keyword: Keyword, hint1: str,
                    hint2: str = '') -> (Fix | None, str):
        index = fix.index(str(keyword))
        stmt1 = fix[:index].rstrip()
        if not self.is_valid_statement(stmt1):
            if self.syntax_error != '':
                return None, self.syntax_error
            return None, hint1
        stmt2 = fix[index + len(str(keyword)):].lstrip()
        if not self.is_valid_statement(stmt2):
            if self.syntax_error != '':
                return None, self.syntax_error
            return None, (hint2 if hint2 != '' else hint1)
        return self.create_fix_with_type(lineno, original_fix, typ, stmt1, keyword, stmt2), ''

    def check_add(self, lineno: int, fix: str) -> (Fix | None, str):
        addition = fix.replace('add ', '')
        try:
            return self.check_stmts(lineno, fix, FixType.ADD, addition, Keyword.BEFORE,
                                    'after add should follow a valid Python statement',
                                    'the position should be a valid Python statement')
        except ValueError:
            try:
                return self.check_stmts(lineno, fix, FixType.ADD, addition, Keyword.AFTER,
                                        'after add should follow a valid Python statement',
                                        'the position should be a valid Python statement')
            except ValueError:
                return None, 'maybe add \'before\' or \'after\'?'

    def check_replace(self, lineno: int, fix: str) -> (Fix | None, str):
        replacement = fix.replace('replace ', '')
        try:
            return self.check_stmts(lineno, fix, FixType.REPLACE, replacement, Keyword.WITH,
                                    'maybe use \'change\' instead?')
        except ValueError:
            return None, 'maybe add \'with\'?'

    def check_change(self, lineno: int, fix: str) -> (Fix | None, str):
        change = fix.replace('change ', '')
        try:
            index = change.index('into')
            exp1 = change[:index].rstrip()
            if self.is_valid_statement(exp1):  # exp1 is a statement, not an expression, so it should use 'replace'
                return None, 'maybe use \'replace\' instead?'
            exp2 = change[index + len('into'):].lstrip()
            if not self.is_valid_statement(exp2):
                return Change(lineno, fix, exp1, exp2), ''
            return None, 'maybe use \'replace\' instead?'
        except ValueError:
            return None, 'maybe add \'into\'?'

    def check_remove(self, lineno: int, fix: str) -> (Fix | None, str):
        removal = fix.replace('remove ', '')
        if removal.startswith('#'):  # comment
            return None, 'comments should not be removed'
        if self.is_valid_statement(removal):
            return Remove(lineno, fix, removal), ''
        return None, 'after remove should follow a valid Python statement'

    def check_grammar(self, lineno: int, llm_fix: str) -> (Fix | None, str):
        fix = self.remove_quotes(llm_fix)

        if fix.startswith('move'):
            return self.check_move(lineno, fix)
        if fix.startswith('add'):
            return self.check_add(lineno, fix)
        if fix.startswith('replace'):
            return self.check_replace(lineno, fix)
        if fix.startswith('change'):
            return self.check_change(lineno, fix)
        if fix.startswith('remove'):
            return self.check_remove(lineno, fix)
        if fix.startswith('insert'):
            return None, 'maybe use \'add\' instead?'
        return None, ''
