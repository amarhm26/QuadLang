def parse_to_quadruples(code_lines):
    quads = []
    for line in code_lines:
        line = line.strip()
        if line.startswith("print"):
            var = line.split()[1]
            quads.append(('print', None, None, var))
        elif '=' in line:
            var, expr = map(str.strip, line.split('='))
            tokens = expr.split()
            if len(tokens) == 1:
                quads.append(('=', tokens[0], None, var))
            elif len(tokens) == 3:
                arg1, op, arg2 = tokens
                quads.append((op, arg1, arg2, var))
            else:
                print(f"Syntax Error: {line}")
        elif line:
            print(f"Unsupported syntax: {line}")
    return quads
