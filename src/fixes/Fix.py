import ast
from _ast import Return, Assign, AugAssign, Expr, Call, Attribute, Name

from src.llm.InvalidFixError import InvalidFixError
from src.fixes.Add import Add
from src.fixes.FixType import FixType
from src.fixes.Change import Change
from src.fixes.Move import Move
from src.fixes.Remove import Remove
from src.fixes.Replace import Replace


class Fix:
    def __init__(self, lineno: int, text: str, check: bool):
        self.lineno: int = lineno
        if check:
            self.syntax_error: str = ''
            matches, hint, typ = self.check_grammar(text)
            self.typ: FixType | None = typ
            if not matches:
                raise InvalidFixError(hint)
        else:
            self.typ: FixType | None = None
        self.text: str = text

    def __str__(self):
        return 'Line ' + str(self.lineno) + ': ' + self.text

    def __eq__(self, other):
        if isinstance(other, Fix):
            if self.lineno != other.lineno:
                return False
            return self.text.replace('\"', '') == other.text.replace('\"', '')
        return False

    def equivalent(self, other):
        if not isinstance(other, Fix):
            return False
        if self.lineno != other.lineno:
            return False
        if isinstance(self.typ, Add) and isinstance(other.typ, Replace):
            if self.typ.keyword == 'before':
                update = self.typ.stmt1 + ' ' + self.typ.stmt2
                return update == other.typ.stmt2
            if self.typ.keyword == 'after':
                update = self.typ.stmt2 + ' ' + self.typ.stmt1
                return update == other.typ.stmt2
        if isinstance(self.typ, Replace) and isinstance(other.typ, Add):
            return other.equivalent(self)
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

    def check_move(self, fix: str) -> (bool, str, FixType | None):
        move = fix.replace('move ', '')
        try:
            return self.check_stmts('move', move, 'inside', 'after move should follow a valid Python statement',
                                    'the position should be a valid Python statement')
        except ValueError:
            try:
                return self.check_stmts('move', move, 'outside', 'after move should follow a valid Python statement',
                                        'the position should be a valid Python statement')
            except ValueError:
                try:
                    return self.check_stmts('move', move, 'before', 'after move should follow a valid Python statement',
                                            'the position should be a valid Python statement')
                except ValueError:
                    try:
                        return self.check_stmts('move', move, 'after', 'after move should follow a valid Python '
                                                'statement', 'the position should be a valid Python statement')
                    except ValueError:
                        return False, 'maybe add \'before\' or \'after\'?', None

    @staticmethod
    def create_fix_type(typ: str, stmt1: str, keyword: str, stmt2: str) -> FixType | None:
        match typ:
            case 'add': return Add(stmt1, keyword, stmt2)
            case 'replace': return Replace(stmt1, stmt2)
            case 'move': return Move(stmt1, keyword, stmt2)
        return None

    def check_stmts(self, typ: str, fix: str, keyword: str, hint1: str, hint2: str = '') -> (bool, str, FixType | None):
        index = fix.index(keyword)
        stmt1 = fix[:index].rstrip()
        if not self.is_valid_statement(stmt1):
            if self.syntax_error != '':
                return False, self.syntax_error, None
            return False, hint1, None
        stmt2 = fix[index + len(keyword):].lstrip()
        if not self.is_valid_statement(stmt2):
            if self.syntax_error != '':
                return False, self.syntax_error, None
            return False, (hint2 if hint2 != '' else hint1), None
        return True, '', self.create_fix_type(typ, stmt1, keyword, stmt2)

    def check_add(self, fix: str) -> (bool, str, FixType | None):
        addition = fix.replace('add ', '')
        try:
            return self.check_stmts('add', addition, 'before', 'after add should follow a valid Python statement',
                                    'the position should be a valid Python statement')
        except ValueError:
            try:
                return self.check_stmts('add', addition, 'after', 'after add should follow a valid Python statement',
                                        'the position should be a valid Python statement')
            except ValueError:
                return False, 'maybe add \'before\' or \'after\'?', None

    def check_replace(self, fix: str) -> (bool, str, FixType | None):
        replacement = fix.replace('replace ', '')
        try:
            return self.check_stmts('replace', replacement, 'with', 'maybe use \'change\' instead?')
        except ValueError:
            return False, 'maybe add \'with\'?', None

    def check_change(self, fix: str) -> (bool, str, FixType | None):
        change = fix.replace('change ', '')
        try:
            index = change.index('into')
            exp1 = change[:index].rstrip()
            if self.is_valid_statement(exp1):  # exp1 is a statement, not an expression, so it should use 'replace'
                return False, 'maybe use \'replace\' instead?', None
            exp2 = change[index + len('into'):].lstrip()
            if not self.is_valid_statement(exp2):
                return True, '', Change(exp1, exp2)
            return False, 'maybe use \'replace\' instead?', None
        except ValueError:
            return False, 'maybe add \'into\'?', None

    def check_remove(self, fix: str) -> (bool, str, FixType | None):
        removal = fix.replace('remove ', '')
        if removal.startswith('#'):  # comment
            return False, 'comments should not be removed', None
        if self.is_valid_statement(removal):
            return True, '', Remove(removal)
        return False, 'after remove should follow a valid Python statement', None

    def check_grammar(self, llm_fix: str) -> (bool, str, FixType | None):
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
            return False, 'maybe use \'add\' instead?', None
        return False, '', None
