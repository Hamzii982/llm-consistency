def is_valid_statement(stmt: str) -> bool:
    if stmt.startswith('while') or stmt.startswith('if') or stmt.startswith('elif') or stmt.startswith('return') or \
            stmt.startswith('print'):
        return True
    if '=' in stmt or '+=' in stmt or '-=' in stmt:
        return True
    return False


def matches_grammar(fix: str) -> bool:
    if fix.startswith('move'):
        move = fix.replace('move ', '')
        return is_valid_statement(move)
    if fix.startswith('add'):
        addition = fix.replace('add ', '')
        return is_valid_statement(addition)
    if fix.startswith('replace'):
        replacement = fix.replace('replace ', '')
        try:
            index = replacement.index('with')
            stmt1 = replacement[:index].rstrip()
            if not is_valid_statement(stmt1):
                return False
            stmt2 = replacement[index + len('with'):].lstrip()
            return is_valid_statement(stmt2)
        except ValueError:
            return False
    if fix.startswith('change'):
        change = fix.replace('change ', '')
        try:
            index = change.index('into')
            exp1 = change[:index].rstrip()
            if is_valid_statement(exp1):  # exp1 is a statement, not an expression, so the model should use 'replace'
                return False
            exp2 = change[index + len('into'):].lstrip()
            return not is_valid_statement(exp2)
        except ValueError:
            return False
    return False
