class QuadrupleVM:
    def __init__(self, code):
        self.code = code
        self.vars = {}

    def execute(self):
        for i, quad in enumerate(self.code):
            op, arg1, arg2, result = quad
            try:
                if op == '=':
                    self.vars[result] = self._get_value(arg1)
                elif op == '+':
                    self.vars[result] = self._get_value(arg1) + self._get_value(arg2)
                elif op == '-':
                    self.vars[result] = self._get_value(arg1) - self._get_value(arg2)
                elif op == '*':
                    self.vars[result] = self._get_value(arg1) * self._get_value(arg2)
                elif op == '/':
                    self.vars[result] = self._get_value(arg1) / self._get_value(arg2)
                elif op == 'print':
                    print(f"{result} = {self.vars.get(result, 'undefined')}")
                else:
                    print(f"Unknown operation '{op}' at instruction {i}")
            except Exception as e:
                print(f"Runtime Error at instruction {i}: {e}")

    def _get_value(self, x):
        try:
            return int(x)
        except:
            return self.vars.get(x, 0)
