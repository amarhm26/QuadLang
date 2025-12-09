import re

class Interpreter:
    def __init__(self):
        self.variables = {}
        self.quadruples = []
        self.labels = {}
        self.instruction_pointer = 0
        self.loop_stack = []

    def input_code(self):
        print("Enter your code line by line. Type 'end' alone to finish input.")
        lines = []
        while True:
            line = input(">> ").strip()
            if line == 'end':
                break
            if line:
                lines.append(line)
        return lines

    def parse_line(self, line):
        if line.startswith("take "):
            m = re.match(r"take (\w+) = \?", line)
            if not m:
                raise ValueError(f"Invalid syntax for take: {line}")
            var = m.group(1)
            return ('take', var)

        elif line.startswith("say "):
            content = line[4:].strip()
            return ('say', content)

        elif line.startswith("set "):
            m = re.match(r"set (\w+) = (.+)", line)
            if not m:
                raise ValueError(f"Invalid syntax for set: {line}")
            var = m.group(1)
            expr = m.group(2)
            return ('set', var, expr)

        elif line.startswith("show "):
            var = line[5:].strip()
            return ('show', var)

        elif line.startswith("when true "):
            condition = line[len("when true "):].strip()
            return ('when_true', condition)

        elif line.startswith("when nt true "):
            condition = line[len("when nt true "):].strip()
            return ('when_nt_true', condition)

        elif line.startswith("if or "):
            condition = line[len("if or "):].strip()
            return ('if_or', condition)

        elif line.startswith("if "):
            condition = line[len("if "):].strip()
            return ('if', condition)

        elif line == "reto 0":
            return ('reto', 0)

        elif line == "end":
            return ('end',)

        else:
            raise ValueError(f"Unknown command or syntax: {line}")

    def parse_expr(self, expr):
        expr_eval = expr
        for var in self.variables:
            expr_eval = re.sub(rf'\b{var}\b', str(self.variables[var]), expr_eval)
        try:
            result = eval(expr_eval)
            return result
        except Exception as e:
            raise ValueError(f"Error evaluating expression '{expr}': {e}")

    def generate_quadruples(self, lines):
        self.quadruples = []
        self.labels = {}
        self.loop_stack = []
        for idx, line in enumerate(lines):
            try:
                parsed = self.parse_line(line)
            except ValueError as e:
                print(f"Parsing error at line {idx+1}: {e}")
                return False

            op = parsed[0]

            if op == 'take':
                var = parsed[1]
                self.quadruples.append(('take', var, None, None))
            elif op == 'say':
                content = parsed[1]
                self.quadruples.append(('say', content, None, None))
            elif op == 'set':
                var, expr = parsed[1], parsed[2]
                self.quadruples.append(('set', var, expr, None))
            elif op == 'show':
                var = parsed[1]
                self.quadruples.append(('show', var, None, None))
            elif op == 'when_true':
                condition = parsed[1]
                loop_start = len(self.quadruples)
                self.labels[f"loop_start_{loop_start}"] = loop_start
                self.quadruples.append(('when_true', condition, None, None))
                self.loop_stack.append(loop_start)
            elif op == 'when_nt_true':
                condition = parsed[1]
                loop_start = len(self.quadruples)
                self.labels[f"loop_start_{loop_start}"] = loop_start
                self.quadruples.append(('when_nt_true', condition, None, None))
                self.loop_stack.append(loop_start)
            elif op == 'if':
                condition = parsed[1]
                self.quadruples.append(('if', condition, None, None))
            elif op == 'if_or':
                condition = parsed[1]
                self.quadruples.append(('if_or', condition, None, None))
            elif op == 'reto':
                self.quadruples.append(('reto', parsed[1], None, None))
            elif op == 'end':
                if self.loop_stack:
                    loop_start = self.loop_stack.pop()
                    self.quadruples.append(('jump', loop_start, None, None))
                    loop_end = len(self.quadruples)
                    self.labels[f"loop_end_{loop_start}"] = loop_end
                    if self.quadruples[loop_start][0] == 'when_true':
                        self.quadruples[loop_start] = ('when_true', self.quadruples[loop_start][1], None, loop_end)
                    elif self.quadruples[loop_start][0] == 'when_nt_true':
                        self.quadruples[loop_start] = ('when_nt_true', self.quadruples[loop_start][1], None, loop_end)
                else:
                    self.quadruples.append(('end', None, None, None))
            else:
                print(f"Unknown opcode {op}")
                return False
        return True

    def evaluate_condition(self, cond):
        cond_eval = cond
        for var in self.variables:
            cond_eval = re.sub(rf'\b{var}\b', str(self.variables[var]), cond_eval)
        try:
            return eval(cond_eval)
        except Exception as e:
            raise ValueError(f"Error evaluating condition '{cond}': {e}")

    def run(self):
        self.instruction_pointer = 0
        while self.instruction_pointer < len(self.quadruples):
            quad = self.quadruples[self.instruction_pointer]
            op = quad[0]

            if op == 'take':
                var = quad[1]
                val = input(f"Enter value for {var}: ")
                if val.isdigit():
                    val = int(val)
                else:
                    try:
                        val = float(val)
                    except:
                        val = val
                self.variables[var] = val
                self.instruction_pointer += 1

            elif op == 'say':
                content = quad[1]
                if content in self.variables:
                    print(self.variables[content])
                else:
                    print(content)
                self.instruction_pointer += 1

            elif op == 'set':
                var, expr = quad[1], quad[2]
                try:
                    val = self.parse_expr(expr)
                    self.variables[var] = val
                except Exception as e:
                    print(f"Runtime error at instruction {self.instruction_pointer}: {e}")
                    return
                self.instruction_pointer += 1

            elif op == 'show':
                var = quad[1]
                if var in self.variables:
                    print(f"{var} = {self.variables[var]}")
                else:
                    print(f"Variable '{var}' is not defined")
                self.instruction_pointer += 1

            elif op == 'when_true':
                condition, jump_to = quad[1], quad[3]
                try:
                    cond_val = self.evaluate_condition(condition)
                except Exception as e:
                    print(f"Runtime error at instruction {self.instruction_pointer}: {e}")
                    return
                if not cond_val:
                    if jump_to is not None:
                        self.instruction_pointer = jump_to
                    else:
                        self.instruction_pointer += 1
                else:
                    self.instruction_pointer += 1

            elif op == 'when_nt_true':
                condition, jump_to = quad[1], quad[3]
                try:
                    cond_val = self.evaluate_condition(condition)
                except Exception as e:
                    print(f"Runtime error at instruction {self.instruction_pointer}: {e}")
                    return
                if cond_val:
                    if jump_to is not None:
                        self.instruction_pointer = jump_to
                    else:
                        self.instruction_pointer += 1
                else:
                    self.instruction_pointer += 1

            elif op == 'if':
                condition = quad[1]
                try:
                    cond_val = self.evaluate_condition(condition)
                except Exception as e:
                    print(f"Runtime error at instruction {self.instruction_pointer}: {e}")
                    return
                if cond_val:
                    self.instruction_pointer += 1
                else:
                    self.instruction_pointer += 2

            elif op == 'if_or':
                condition = quad[1]
                try:
                    cond_val = self.evaluate_condition(condition)
                except Exception as e:
                    print(f"Runtime error at instruction {self.instruction_pointer}: {e}")
                    return
                if cond_val:
                    self.instruction_pointer += 1
                else:
                    self.instruction_pointer += 2

            elif op == 'reto':
                print("Restarting interpreter...")
                self.variables.clear()
                self.instruction_pointer = 0
                continue

            elif op == 'jump':
                target = quad[1]
                self.instruction_pointer = target

if __name__ == "__main__":
    interpreter = Interpreter()
    code_lines = interpreter.input_code()
    if interpreter.generate_quadruples(code_lines):
        interpreter.run()
    else:
        print("Error in code. Fix and try again.")
