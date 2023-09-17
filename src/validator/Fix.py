import ast
from _ast import Return, Assign, AugAssign, Expr, Call

from src.llm.InvalidFixError import InvalidFixError


class Fix:
    def __init__(self, lineno: int, text: str):
        self.lineno = lineno
        self.syntax_error: bool = False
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
        self.syntax_error = False
        statement_with_indentation = False
        if stmt.startswith('else') or stmt.startswith('elif'):
            return True
        if stmt.startswith('while') or stmt.startswith('for') or stmt.startswith('if') or \
                stmt.startswith('class') or stmt.startswith('def'):
            statement_with_indentation = True
        try:
            stmt_node = ast.parse(stmt).body[0]
        except IndentationError:  # if, while, for, class, def require an indentation block
            return statement_with_indentation
        except SyntaxError:
            self.syntax_error = True
            return False
        if isinstance(stmt_node, Return):
            return True
        if isinstance(stmt_node, Assign) or isinstance(stmt_node, AugAssign):
            return True
        if isinstance(stmt_node, Expr) and isinstance(stmt_node.value, Call):
            return True
        return False

    def check_grammar(self, llm_fix: str) -> (bool, str):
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

        if fix.startswith('move'):
            move = fix.replace('move ', '')
            if self.is_valid_statement(move):
                return True, ''
            return False, 'after move should follow a valid Python statement'
        if fix.startswith('add'):
            addition = fix.replace('add ', '')
            if self.is_valid_statement(addition):
                return True, ''
            return False, 'after add should follow a valid Python statement'
        if fix.startswith('replace'):
            replacement = fix.replace('replace ', '')
            try:
                index = replacement.index('with')
                stmt1 = replacement[:index].rstrip()
                if not self.is_valid_statement(stmt1):
                    if self.syntax_error:
                        return False, 'please use valid Python syntax'
                    return False, 'maybe use \'change\' instead?'
                stmt2 = replacement[index + len('with'):].lstrip()
                if not self.is_valid_statement(stmt2):
                    if self.syntax_error:
                        return False, 'please use valid Python syntax'
                    return False, 'maybe use \'change\' instead?'
                return True, ''
            except ValueError:
                return False, 'maybe add \'with\'?'
        if fix.startswith('change'):
            change = fix.replace('change ', '')
            try:
                index = change.index('into')
                exp1 = change[:index].rstrip()
                if self.is_valid_statement(
                        exp1):  # exp1 is a statement, not an expression, so the model should use 'replace'
                    return False, 'maybe use \'replace\' instead?'
                exp2 = change[index + len('into'):].lstrip()
                if not self.is_valid_statement(exp2):
                    return True, ''
                return False, 'maybe use \'replace\' instead?'
            except ValueError:
                return False, 'maybe add \'into\'?'
        if fix.startswith('remove'):
            removal = fix.replace('remove ', '')
            if removal.startswith('#'):  # comment
                return False, 'comments should not be removed'
            if self.is_valid_statement(removal):
                return True, ''
            return False, 'after remove should follow a valid Python statement'
        if fix.startswith('insert'):
            return False, 'maybe use \'add\' instead?'
        return False, ''
