# Custom Programming Language Interpreter (Python)

This project is a fully functional interpreter for a **custom-designed programming language**, built using Python.  
It supports variables, arithmetic expressions, conditionals, loops, I/O operations, custom keywords, and quadruple (4-tuple) intermediate code generation.

The interpreter parses each line of the custom language, converts it into quadruples, and executes them with a controlled instruction pointer — similar to how real compilers/interpreters work.

---

## Features

### Custom Programming Language
Supports commands like:
- `take x = ?` — input a value  
- `say hello` — print text  
- `set x = expr` — assign computed value  
- `show x` — print variable  
- `if condition` — simple conditional  
- `if or condition` — OR-based conditional  
- `when true condition` — loop (runs when condition is TRUE)  
- `when nt true condition` — loop (runs when condition is NOT true)  
- `reto 0` — restart interpreter  
- `end` — close loop or terminate program  

### Quadruple (Intermediate Code) Generation
Each parsed line is converted to a quadruple:
(opcode, arg1, arg2, jump)

markdown
Copy code
This simulates compiler IR (Intermediate Representation).

### Loop Handling
- Nested loops supported  
- Uses a loop stack  
- Auto-inserts backward jumps  
- Conditional loops based on `true` or `not true` conditions  

### Expression Evaluation
Automatically replaces variables in expressions and evaluates them safely:
set x = a + b * 2

yaml
Copy code

### Condition Evaluation
- Supports arbitrary Python-compatible boolean expressions  
- Replaces variables before evaluation  

### Full Execution Engine
Internal interpreter runs:
- Input handling  
- Variable store  
- Instruction pointer jumping  
- Loop logic  
- Restart logic  

---

## File Structure

interpreter/
│
├── interpreter.py # Main interpreter code
└── README.md # Documentation

yaml
Copy code

---

## Language Syntax (Custom DSL)

### 1️ Input
take x = ?

shell
Copy code

### 2️ Print literal text
say Hello World

shell
Copy code

### 3️ Print variable
show x

shell
Copy code

### 4️ Variable assignment
set total = a + b * 3

shell
Copy code

### 5️ Simple IF
if x > 10
say big
end

shell
Copy code

### 6️ OR IF
if or x > 10 or y == 5
say ok
end

vbnet
Copy code

### 7️ Loop (runs while condition true)
when true x < 5
say looping
set x = x + 1
end

vbnet
Copy code

### 8️ Opposite loop (while NOT true)
when nt true x > 10
say increasing
set x = x + 2
end

shell
Copy code

### 9️ Restart interpreter
reto 0

vbnet
Copy code

### 10 End loop or end program
end

yaml
Copy code

---

##  Quadruple Examples

### For:
set x = a + b

yaml
Copy code

Generated quadruple:
('set', 'x', 'a + b', None)

shell
Copy code

### For loops:
when true x < 5
...
end

makefile
Copy code

Generates:
('when_true', 'x < 5', None, jump_end)
('jump', loop_start, None, None)

yaml
Copy code

---

##  How to Run

Run the interpreter:

python interpreter.py

css
Copy code

Enter code line by line:

take a = ?
take b = ?
set c = a + b
say The result is
show c
end

makefile
Copy code

Type:

end

yaml
Copy code

to finish entering code and run it.

---

##  How It Works Internally

### 1. Input & Parsing  
Each line is parsed and converted to a structured tuple.

### 2. Quadruple Generation  
The interpreter builds:
- control flow  
- conditional jumps  
- loop jumps  
- restart logic  

### 3. Execution Engine  
A pointer (`instruction_pointer`) walks through quadruples and executes them with full variable management.

### 4. Loop Resolution  
Loop start/end positions stored in `loop_stack`  
Jump addresses patched after encountering `end`.

### 5. Expression/Condition Evaluation  
Variables are substituted into expressions before evaluation.

---

##  Why This Project Is Useful

You showcase strong concepts:

- Interpreter design  
- Compiler principles  
- Custom language parsing  
- Quadruple IR generation  
- Control flow handling  
- Dynamic expression evaluation  
- Execution environment simulation  

This is excellent for demonstrating knowledge in:

✔ Compilers  
✔ Programming languages  
✔ Python automation  
✔ Parsing & interpreters  
✔ Control-flow design  

---

##  Future Improvements (Optional)

You can extend this to:
- Add functions  
- Add async I/O  
- Add typed variables (int/float/string)  
- Add better error diagnostics  
- Add file execution (run code from `.txt`)  
- Build GUI editor for the language 
