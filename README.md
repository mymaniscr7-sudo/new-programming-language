# <img src="eazy_logo.svg" width="48" height="48" align="center"> Eazy Programming Language v2.0

**The programming language that feels like writing, not coding.**

Eazy is a beginner-friendly programming language with natural English syntax, built with a professional compiler architecture (Tokenizer → Parser → AST → Interpreter/Codegen).

## Features

✨ **Natural Syntax** - Write code that reads like English  
🏗️ **Professional Architecture** - Built on AST with proper error handling  
🔄 **Control Structures** - `if/then/else/end` and `while/do/end` loops  
🎲 **Built-in Functions** - `random` and `clear`  
🐚 **Interactive Shell** - Full REPL for live coding  
🔧 **Code Generation** - Transpile to Python or JavaScript  
📦 **Standalone** - Runs as a native `.exe` without Python  

## Roadmap

- ✅ **Phase 1**: Core Engine (Tokenizer, AST, Parser, Interpreter)
- ✅ **Phase 2**: Control Structures & Standard Library
- ✅ **Phase 3**: Code Generators (Python, JavaScript)
- ✅ **Phase 4**: CLI Tool
- ✅ **Phase 5**: Examples & Documentation
- ✅ **Phase 6**: Standalone Executable
- ✅ **Phase 7**: Advanced Features (Else, While, comparisons)
- ✅ **Phase 8**: Interactive REPL
- ✅ **Phase 9**: Visual Branding (Logo)

## Quick Start

### Installation
No installation needed! Just have Python 3.6+ installed, or use the standalone `eazy.exe`.

### Run a Program
```bash
python eazy.py run program.ez
# or simply
dist\eazy.exe run program.ez
```

### Your First Program
Create `hello.ez`:
```
say "Hello World!"
ask name "What is your name?"
say "Nice to meet you" name
```

Run it:
```bash
python eazy.py hello.ez
```

## Language Guide

### Basic Commands

**Print (`say`)**
```
say "Hello World"
say "Your age is" age
say 10 times 5
```

**Input (`ask`)**
```
ask name "What is your name?"
ask age "How old are you?"
```
Numbers are automatically converted!

**Variables**
```
my age is 25
score is 100
my result is 10 plus 5
```

### Math Operations
```
my x is 10 plus 5      # 15
my y is 20 minus 3     # 17
my z is 4 times 7      # 28
my w is 100 divided by 4  # 25
```

### Control Structures

**If Statements**
```
if age at least 18 then
    say "Access granted"
else
    say "Access denied"
end
```

**Loops**
```
# Repeat loop
repeat 5 times
    say "Hello!"
end

# While loop
my count is 1
while count less than 10 do
    say "Counting:" count
    count is count plus 1
end
```

### Built-in Functions
```
my lucky is random     # Random number 1-100
clear                  # Clear screen
```

## Code Generation

### Generate Python
```bash
python eazy.py build program.ez -t python
python program.py
```

### Generate JavaScript
```bash
python eazy.py build program.ez -t js
node program.js
```

## Examples

Check the `examples/` folder for:
- `calculator.ez` - Simple calculator
- `countdown.ez` - Countdown timer
- `math_quiz.ez` - Interactive math quiz
- `guessing_game.ez` - Number guessing game
- `adventure.ez` - Text adventure game (RPG)

## CLI Reference

```bash
# Start Interactive Shell
python eazy.py

# Run a program
python eazy.py run program.ez

# Transpile to Python
python eazy.py build program.ez -t python

# Transpile to JavaScript
python eazy.py build program.ez -t js

# Get help
python eazy.py --help
```

## Architecture

Eazy v2.0 uses a professional compiler pipeline:

```
Source Code (.ez)
    ↓
Tokenizer (Lexer)
    ↓
Tokens
    ↓
Parser
    ↓
AST (Abstract Syntax Tree)
    ↓
Interpreter OR Code Generator
    ↓
Execution OR Generated Code (.py/.js)
```

## Versioning

**Current Version:** 2.0  
**Status:** Production Ready  

---

**Start coding the Eazy way!** 🚀
