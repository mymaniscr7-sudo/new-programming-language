# Eazy Language Changelog

## Version 2.0 (2026-02-06)

### Major Rewrite - Professional Architecture

**Core Engine**
- ✅ Implemented proper Tokenizer with line number tracking
- ✅ Built AST (Abstract Syntax Tree) representation
- ✅ Created recursive descent Parser
- ✅ Centralized error system with helpful messages

**Language Features**
- ✅ Control structures: `if/then/end` and `repeat/times/end`
- ✅ Built-in functions: `random` (1-100) and `clear`
- ✅ Auto-conversion of numeric input
- ✅ Inline math in `say` commands
- ✅ Comparison operators: `greater than`, `less than`, `equal to`

**Code Generation**
- ✅ Python transpiler - generates clean Python 3 code
- ✅ JavaScript transpiler - generates Node.js compatible code
- ✅ Preserves program structure and logic

**Tooling**
- ✅ CLI with `run` and `build` commands
- ✅ Target selection: `-t python` or `-t js`
- ✅ Custom output file support: `-o filename`
- ✅ Backward compatibility (direct file execution)

**Examples**
- ✅ Calculator (`calculator.ez`)
- ✅ Countdown timer (`countdown.ez`)
- ✅ Math quiz (`math_quiz.ez`)
- ✅ Number guessing game (`guessing_game.ez`)

**Documentation**
- ✅ Comprehensive README
- ✅ Language specification
- ✅ Complete walkthrough
- ✅ Error explanations

### Breaking Changes from v1.0
- Syntax is now frozen and stable
- Error messages include line numbers
- Keywords are case-insensitive
- Variables are case-sensitive

---

## Version 1.0 (Initial Prototype)

**Basic Features**
- Simple string-based interpreter
- Basic commands: `say`, `ask`, `my ... is`
- Math operations: `plus`, `minus`, `times`, `divided by`
- Ad-hoc error handling

**Limitations**
- No control structures
- No code generation
- Basic error messages
- String-based parsing

---

**Current Version:** 2.0  
**Status:** Production Ready  
**Syntax:** Frozen
