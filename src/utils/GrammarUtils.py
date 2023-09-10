import ast
from _ast import Return, Assign, AugAssign, Expr, Call


def is_valid_statement(stmt: str) -> bool:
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
    if isinstance(stmt_node, Return):
        return True
    if isinstance(stmt_node, Assign) or isinstance(stmt_node, AugAssign):
        return True
    if isinstance(stmt_node, Expr) and isinstance(stmt_node.value, Call):
        return True
    return False


def check_grammar(llm_fix: str) -> (bool, str):
    fix = ''
    if '\"' in llm_fix:
        remove = True
        last_index = 0
        for i in range(len(llm_fix) - 1):
            if llm_fix[i] == '\"':
                if llm_fix[i+1] == '\"':
                    fix += '\"\"'
                    remove = False
                    i += 1
                elif remove:
                    fix += ''
                    remove = True
            else:
                fix += llm_fix[i]
            last_index = i
        if last_index != len(llm_fix) - 1 and not remove:
            fix += llm_fix[-1]
    else:
        fix = llm_fix

    if fix.startswith('move'):
        move = fix.replace('move ', '')
        return is_valid_statement(move), ''
    if fix.startswith('add'):
        addition = fix.replace('add ', '')
        return is_valid_statement(addition), ''
    if fix.startswith('replace'):
        replacement = fix.replace('replace ', '')
        try:
            index = replacement.index('with')
            stmt1 = replacement[:index].rstrip()
            if not is_valid_statement(stmt1):
                return False, 'maybe use \'change\' instead?'
            stmt2 = replacement[index + len('with'):].lstrip()
            if not is_valid_statement(stmt2):
                return False, 'maybe use \'change\' instead?'
            return True, ''
        except ValueError:
            return False, 'maybe add \'with\'?'
    if fix.startswith('change'):
        change = fix.replace('change ', '')
        try:
            index = change.index('into')
            exp1 = change[:index].rstrip()
            if is_valid_statement(exp1):  # exp1 is a statement, not an expression, so the model should use 'replace'
                return False, 'maybe use \'replace\' instead?'
            exp2 = change[index + len('into'):].lstrip()
            if not is_valid_statement(exp2):
                return True, ''
            return False, 'maybe use \'replace\' instead?'
        except ValueError:
            return False, 'maybe add \'into\'?'
    if fix.startswith('insert'):
        return False, 'maybe use \'add\' instead?'
    return False, ''
