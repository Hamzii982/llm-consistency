import ast
from _ast import Return, Assign, AugAssign, Expr, Call, Attribute, Name, If, For
from typing import Optional

from src.fixes.executable.ExecutableFix import ExecutableFix
from src.fixes.executable.Create import Create
from src.fixes.Fix import Fix
from src.fixes.Keyword import Keyword
from src.fixes.executable.Remove import Remove
from src.fixes.executable.Replace import Replace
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
        if isinstance(stmt_node, If) or isinstance(stmt_node, For):  # one line if or for statement
            return True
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
    def remove_quotes(llm_fix: str, quote: str) -> str:
        fix = ''
        length = len(llm_fix)
        if quote in llm_fix:
            remove = True
            end = False
            i = 0
            while i < length - 1:
                if llm_fix[i:].startswith('print'):
                    # we do not remove quotes inside print statements
                    index_end_print = llm_fix[i:].index(')')
                    fix += llm_fix[i: i + index_end_print + 1]
                    i += index_end_print + 1
                    if i == length:
                        end = True
                    continue
                if llm_fix[i] == quote:
                    if llm_fix[i + 1] == quote:
                        fix += quote + quote
                        remove = False
                        i += 1
                        if i == length - 1:
                            end = True
                    elif i < length - 2 and llm_fix[i + 1] == ' ' and llm_fix[i + 2] == quote:
                        fix += quote + ' ' + quote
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
            if not end and (llm_fix[-1] != quote or (llm_fix[-1] == quote and fix[-1] == quote and fix[-2] != quote)):
                fix += llm_fix[-1]
        else:
            fix = llm_fix
        return fix

    def remove_all_quotes(self, llm_fix: str) -> str:
        # remove quotes withing the fix (not within the explanation)
        result = self.remove_quotes(llm_fix, '\"')
        return self.remove_quotes(result, '\'')

    def check_create(self, lineno: int, fix: str, explanation: str) -> (Optional[ExecutableFix], str):
        stmt_with_indentation = fix.replace('create new line and add ', '')
        stmt = stmt_with_indentation.lstrip()
        indentation = stmt_with_indentation[0:stmt_with_indentation.index(stmt)]
        if self.is_valid_statement(stmt):
            return Create(lineno, fix, indentation, stmt, explanation), ''
        return None, 'after add should follow exactly one Python statement with indentation; for multiple ' \
                     'statements please use separate <create>s'

    def check_replace(self, lineno: int, fix: str, explanation: str) -> (Optional[ExecutableFix], str):
        replacement = fix.replace('replace ', '').lstrip()
        try:
            hint = 'after replace should follow exactly one Python statement with indentation; for multiple ' \
                   'statements please use separate <create>s'
            index = replacement.index(str(Keyword.WITH))
            stmt1 = replacement[:index].rstrip()
            stmt2 = replacement[index + len(str(Keyword.WITH)):].lstrip()
            if stmt2 == '' or stmt2 == '""':
                return None, 'please use <remove> instead'
            if stmt1 == stmt2:
                return None, 'the lines which remained unchanged should not be listed'
            if not self.is_valid_statement(stmt1):
                if replacement.count(',') > 3:
                    return None, hint
                if self.syntax_error != '':
                    return None, self.syntax_error
                return None, hint
            if not self.is_valid_statement(stmt2):
                if self.syntax_error != '':
                    return None, self.syntax_error
                return None, hint
            return Replace(lineno, fix, stmt1, stmt2, explanation), ''
        except ValueError:
            return None, 'please add ' + str(Keyword.WITH)

    @staticmethod
    def check_remove(lineno: int, fix: str, explanation: str) -> (Optional[ExecutableFix], str):
        removal = fix.replace('remove entirely', '').lstrip()
        if removal == '':
            return Remove(lineno, fix, explanation), ''
        return None, 'only entire lines can be removed'

    def check_grammar(self, lineno: int, llm_fix: str) -> (Optional[ExecutableFix], str):

        if str(Keyword.BECAUSE) not in llm_fix:
            return None, 'the explanation is missing'

        index = llm_fix.index(str(Keyword.BECAUSE))
        explanation: str = llm_fix[index + len(str(Keyword.BECAUSE)):].lstrip()
        fix = self.remove_all_quotes(llm_fix[:index - 1])

        if fix.startswith('create new line and add'):
            return self.check_create(lineno, fix, explanation)
        if fix.startswith('replace'):
            return self.check_replace(lineno, fix, explanation)
        if fix.startswith('remove'):
            return self.check_remove(lineno, fix, explanation)
        return None, ''
