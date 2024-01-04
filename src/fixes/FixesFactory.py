import ast
from _ast import Return, Assign, AugAssign, Expr, Call, Attribute, Name

from src.fixes.ExecutableFix import ExecutableFix
from src.fixes.Insert import Insert
from src.fixes.Change import Change
from src.fixes.Fix import Fix
from src.fixes.Keyword import Keyword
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

    def check_insert(self, lineno: int, fix: str, explanation: str) -> (ExecutableFix | None, str):
        addition = fix.replace('insert new line and add', '')
        stmt_with_indentation = addition.replace(str(Keyword.BECAUSE) + ' ' + explanation, '')
        stmt = stmt_with_indentation.lstrip()
        indentation = stmt_with_indentation[0:stmt_with_indentation.index(stmt)]
        if self.is_valid_statement(stmt):
            return Insert(lineno, fix, indentation, stmt, explanation)
        return None, 'after add should follow a valid Python statement with indentation'

    def check_replace(self, lineno: int, fix: str, explanation: str) -> (ExecutableFix | None, str):
        replacement = fix.replace('replace ', '')
        replacement = replacement.replace(str(Keyword.BECAUSE) + ' ' + explanation, '').lstrip()
        try:
            hint = 'maybe use \'change\' instead?'
            index = replacement.index(str(Keyword.WITH))
            stmt1 = replacement[:index].rstrip()
            if not self.is_valid_statement(stmt1):
                if self.syntax_error != '':
                    return None, self.syntax_error
                return None, hint
            stmt2 = replacement[index + len(str(Keyword.WITH)):].lstrip()
            if not self.is_valid_statement(stmt2):
                if self.syntax_error != '':
                    return None, self.syntax_error
                return None, hint
            return Replace(lineno, fix, stmt1, stmt2, explanation), ''
        except ValueError:
            return None, 'maybe add \'with\'?'

    def check_change(self, lineno: int, fix: str, explanation: str) -> (ExecutableFix | None, str):
        change = fix.replace('change ', '')
        change = change.replace(str(Keyword.BECAUSE) + ' ' + explanation, '').lstrip()
        try:
            index = change.index(str(Keyword.INTO))
            exp1 = change[:index].rstrip()
            if self.is_valid_statement(exp1):  # exp1 is a statement, not an expression, so it should use 'replace'
                return None, 'maybe use \'replace\' instead?'
            exp2 = change[index + len(str(Keyword.INTO)):].lstrip()
            if not self.is_valid_statement(exp2):
                return Change(lineno, fix, exp1, exp2, explanation), ''
            return None, 'maybe use \'replace\' instead?'
        except ValueError:
            return None, 'maybe add \'into\'?'

    @staticmethod
    def check_remove(lineno: int, fix: str, explanation: str) -> (ExecutableFix | None, str):
        removal = fix.replace('remove entirely because ', '')
        removal = removal.replace(str(Keyword.BECAUSE) + ' ' + explanation, '').lstrip()
        if removal == explanation:
            return Remove(lineno, fix, explanation), ''
        return None, 'only entire lines can be removed'

    def check_grammar(self, lineno: int, llm_fix: str) -> (ExecutableFix | None, str):
        fix = self.remove_quotes(llm_fix)

        if str(Keyword.BECAUSE) not in fix:
            return None, 'the explanation is missing'

        index = fix.index(str(Keyword.BECAUSE))
        explanation: str = fix[index + len(str(Keyword.BECAUSE)):].lstrip()

        if fix.startswith('insert new line and add'):
            return self.check_insert(lineno, fix, explanation)
        if fix.startswith('replace'):
            return self.check_replace(lineno, fix, explanation)
        if fix.startswith('change'):
            return self.check_change(lineno, fix, explanation)
        if fix.startswith('remove'):
            return self.check_remove(lineno, fix, explanation)
        return None, ''
