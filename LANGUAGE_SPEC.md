# Eazy Language Specification v2.0

## Overview
Eazy is a beginner-friendly programming language with natural English syntax.

## Lexical Structure

### Keywords (Case-Insensitive)
- **Commands**: `say`, `ask`, `my`, `is`
- **Math**: `plus`, `minus`, `times`, `divided`, `by`
- **Control**: `if`, `then`, `end`, `repeat`
- **Comparison**: `greater`, `less`, `equal`, `than`, `to`
- **Built-ins**: `random`, `clear`

### Identifiers (Variables)
- **Format**: Letters and underscores only
- **Case**: Case-sensitive (`age` ≠ `Age`)
- **Examples**: `my_age`, `score`, `userName`

### Literals
- **Strings**: Double-quoted `"Hello World"`
- **Numbers**: Integers `42` or floats `3.14`

### Comments
```
# This is a comment
say "Code" # Inline comment
```

## Grammar

### Statements

#### Print Statement
```
say <expression> [<expression> ...]
```
Example:
```
say "Hello"
say "Age:" age
say 10 times 5
```

#### Input Statement
```
ask <variable> <string>
```
Example:
```
ask name "What is your name?"
```

#### Assignment
```
[my] <variable> is <expression>
```
Example:
```
my age is 25
score is 100
```

#### If Statement
```
if <condition> then
    <statements>
end
```
Example:
```
if age greater than 18 then
    say "Adult"
end
```

#### Repeat Loop
```
repeat <expression> times
    <statements>
end
```
Example:
```
repeat 5 times
    say "Hello"
end
```

### Expressions

#### Binary Operations
```
<expression> plus <expression>
<expression> minus <expression>
<expression> times <expression>
<expression> divided by <expression>
```

#### Conditions
```
<expression> greater than <expression>
<expression> less than <expression>
<expression> equal to <expression>
```

Note: `than` and `to` are optional.

#### Built-in Functions
```
random          # Returns 1-100
clear           # Clears screen
```

## Type System

### Automatic Conversion
- Input from `ask` is automatically converted to number if possible
- Otherwise remains as string

### Type Rules
- Math operations require numbers
- Comparison works on any type
- Print converts everything to string

## Execution Model

### Variable Scope
- Global scope only
- Variables must be defined before use

### Control Flow
- Sequential execution
- `if` executes body if condition is true
- `repeat` executes body N times

## Error Handling

### Compile-Time Errors
- Unclosed strings
- Invalid tokens
- Syntax errors

### Runtime Errors
- Undefined variables
- Type errors (math on strings)
- Division by zero

## Code Generation

### Python Target
- Generates readable Python 3 code
- Preserves structure and logic
- Uses standard library only

### JavaScript Target
- Generates Node.js compatible code
- Uses async/await for input
- ES6+ syntax

## Reserved Words
All keywords are reserved and cannot be used as variable names.

## File Extension
`.ez` for Eazy source files

## Character Encoding
UTF-8

---

**Version:** 2.0  
**Status:** Frozen (syntax locked)
