import sys
import re
import random
import os

# --- 1. TokenType & Tokens ---
class TokenType:
    KEYWORD = 'KEYWORD'
    IDENTIFIER = 'IDENTIFIER'
    STRING = 'STRING'
    NUMBER = 'NUMBER'
    OPERATOR = 'OPERATOR'
    EOF = 'EOF'

class Token:
    def __init__(self, type, value, line):
        self.type = type
        self.value = value
        self.line = line

    def __repr__(self):
        return f"Token({self.type}, '{self.value}', Line {self.line})"

# --- 2. Centralized Error System ---
class EazyError(Exception):
    def __init__(self, message, line):
        self.message = message
        self.line = line
        super().__init__(f"Error on line {line}: {message}")

# --- 3. AST Nodes ---
class Node:
    pass

class ProgramNode(Node):
    def __init__(self, statements):
        self.statements = statements

class SayNode(Node):
    def __init__(self, expressions):
        self.expressions = expressions

class AskNode(Node):
    def __init__(self, var_name, prompt):
        self.var_name = var_name
        self.prompt = prompt

class AssignNode(Node):
    def __init__(self, var_name, value_node):
        self.var_name = var_name
        self.value_node = value_node

class BinOpNode(Node):
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right

class LiteralNode(Node):
    def __init__(self, value):
        self.value = value

class VarNode(Node):
    def __init__(self, name):
        self.name = name

class IfNode(Node):
    def __init__(self, condition, then_body, else_body=None):
        self.condition = condition
        self.then_body = then_body
        self.else_body = else_body

class WhileNode(Node):
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body

class RepeatNode(Node):
    def __init__(self, count, body):
        self.count = count
        self.body = body

class ConditionNode(Node):
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right

class BuiltinCallNode(Node):
    def __init__(self, func_name, args):
        self.func_name = func_name
        self.args = args

# --- 4. Lexer (Tokenizer) ---
class Lexer:
    def __init__(self, code):
        self.code = code
        self.pos = 0
        self.line = 1
        self.len = len(code)
        
        self.keywords = {
            'say', 'ask', 'my', 'is', 
            'plus', 'minus', 'times', 'divided', 'by',
            'if', 'then', 'else', 'end', 'repeat', 'while', 'do',
            'greater', 'less', 'equal', 'than', 'to', 'different', 'from',
            'at', 'least', 'most', 'or',
            'random', 'clear'
        }

    def get_tokens(self):
        tokens = []
        while self.pos < self.len:
            char = self.code[self.pos]

            # Whitespace
            if char.isspace():
                if char == '\n':
                    self.line += 1
                self.pos += 1
                continue
            
            # Comments
            if char == '#':
                while self.pos < self.len and self.code[self.pos] != '\n':
                    self.pos += 1
                continue

            # Strings
            if char == '"':
                self.pos += 1
                start = self.pos
                while self.pos < self.len and self.code[self.pos] != '"':
                    if self.code[self.pos] == '\n':
                         raise EazyError("Unclosed string", self.line)
                    self.pos += 1
                
                if self.pos >= self.len:
                    raise EazyError("Unclosed string at EOF", self.line)
                
                value = self.code[start:self.pos]
                tokens.append(Token(TokenType.STRING, value, self.line))
                self.pos += 1 # Skip closing quote
                continue

            # Numbers
            if char.isdigit():
                start = self.pos
                while self.pos < self.len and (self.code[self.pos].isdigit() or self.code[self.pos] == '.'):
                    self.pos += 1
                value = self.code[start:self.pos]
                if value.count('.') > 1:
                     raise EazyError(f"Invalid number '{value}'", self.line)
                tokens.append(Token(TokenType.NUMBER, float(value) if '.' in value else int(value), self.line))
                continue

            # Identifiers & Keywords
            if char.isalpha() or char == '_':
                start = self.pos
                while self.pos < self.len and (self.code[self.pos].isalnum() or self.code[self.pos] == '_'):
                    self.pos += 1
                value = self.code[start:self.pos]
                
                # Case-insensitive keywords check
                if value.lower() in self.keywords:
                    if value.lower() == 'by': 
                        # 'divided by' check? Or just treat 'by' as keyword and parser handles 'divided' then 'by'
                        pass
                    tokens.append(Token(TokenType.KEYWORD, value.lower(), self.line))
                else:
                    # Variables are Case-Sensitive? Plan said: "Case-Sensitive for variables"
                    tokens.append(Token(TokenType.IDENTIFIER, value, self.line))
                continue
            
            raise EazyError(f"Unexpected character '{char}'", self.line)
            
        return tokens

# --- 5. Parser ---
class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self, offset=0):
        if self.pos + offset >= len(self.tokens):
            return Token(TokenType.EOF, '', -1)
        return self.tokens[self.pos + offset]

    def consume(self, expected_type=None, expected_value=None):
        token = self.peek()
        if expected_type and token.type != expected_type:
             raise EazyError(f"Expected {expected_type}, got {token.type}", token.line)
        if expected_value and token.value != expected_value:
             raise EazyError(f"Expected '{expected_value}', got '{token.value}'", token.line)
        self.pos += 1
        return token

    def parse(self):
        statements = []
        while self.peek().type != TokenType.EOF:
            statements.append(self.parse_statement())
        return ProgramNode(statements)

    def parse_statement(self):
        token = self.peek()
        
        if token.type == TokenType.KEYWORD:
            if token.value == 'say':
                return self.parse_say()
            elif token.value == 'ask':
                return self.parse_ask()
            elif token.value == 'my':
                return self.parse_assign()
            elif token.value == 'if':
                return self.parse_if()
            elif token.value == 'repeat':
                return self.parse_repeat()
            elif token.value == 'while':
                return self.parse_while()
        
        # Fallback: maybe assignment without 'my'? or expression?
        # "x is 5"
        if token.type == TokenType.IDENTIFIER:
             if self.peek(1).value == 'is':
                 return self.parse_assign_no_my()
        
        raise EazyError(f"Unknown command or statement starting with '{token.value}'", token.line)

    def parse_say(self):
        # say expr expr ...
        self.consume(TokenType.KEYWORD, 'say')
        if self.peek().type == TokenType.EOF:
             raise EazyError("say what?", self.peek().line)
        
        exprs = []
        # Consume until newline equivalent? Tokenizer swallows newlines.
        # Wait, our tokenizer swallows newlines but stores line numbers.
        # How do we know end of statement?
        # Eazy is "One statement per line".
        # We need to check line numbers!
        
        start_line = self.peek(-1).line
        
        # While on the same line...
        while self.peek().type != TokenType.EOF and self.peek().line == start_line:
             exprs.append(self.parse_expression())
        
        return SayNode(exprs)

    def parse_ask(self):
        # ask var "prompt"
        self.consume(TokenType.KEYWORD, 'ask')
        var = self.consume(TokenType.IDENTIFIER)
        prompt = self.consume(TokenType.STRING)
        return AskNode(var.value, prompt.value)

    def parse_assign(self):
        # my x is expr
        self.consume(TokenType.KEYWORD, 'my')
        var = self.consume(TokenType.IDENTIFIER)
        self.consume(TokenType.KEYWORD, 'is')
        expr = self.parse_expression()
        return AssignNode(var.value, expr)

    def parse_assign_no_my(self):
        # x is expr
        var = self.consume(TokenType.IDENTIFIER)
        self.consume(TokenType.KEYWORD, 'is')
        expr = self.parse_expression()
        return AssignNode(var.value, expr)

    def parse_expression(self):
        # simple binary op support: left (op right)?
        # Limited to one op for now? Or chaining?
        # Plan: "Simple math: val op val" -> One op max?
        # "say 10 times 5" -> 10 times 5 is one expr.
        
        left = self.parse_atom()
        
        # Check for op
        token = self.peek()
        if token.type == TokenType.KEYWORD and token.value in ['plus', 'minus', 'times', 'divided']:
            op = self.consume().value
            if op == 'divided':
                if self.peek().value == 'by':
                    self.consume() # eat 'by'
                else:
                    pass # treat 'divided' as div? User requested 'divided by'.
            
            right = self.parse_atom() # Only one level deep for now to match "Simple"
            return BinOpNode(left, op, right)
        
        return left

    def parse_atom(self):
        token = self.peek()
        if token.type == TokenType.NUMBER:
            return LiteralNode(self.consume().value)
        elif token.type == TokenType.STRING:
            return LiteralNode(self.consume().value)
        elif token.type == TokenType.IDENTIFIER:
            return VarNode(self.consume().value)
        elif token.type == TokenType.KEYWORD:
            # Built-in functions
            if token.value in ['random', 'clear']:
                func_name = self.consume().value
                # For now, no args needed for these builtins
                return BuiltinCallNode(func_name, [])
        
        raise EazyError(f"Expected value, got {token.type}", token.line)

    def parse_if(self):
        # if x greater than 5 then ... else ... end
        self.consume(TokenType.KEYWORD, 'if')
        condition = self.parse_condition()
        self.consume(TokenType.KEYWORD, 'then')
        
        then_body = []
        while self.peek().value not in ['else', 'end'] and self.peek().type != TokenType.EOF:
            then_body.append(self.parse_statement())
        
        else_body = None
        if self.peek().value == 'else':
            self.consume(TokenType.KEYWORD, 'else')
            else_body = []
            while self.peek().value != 'end' and self.peek().type != TokenType.EOF:
                else_body.append(self.parse_statement())
        
        self.consume(TokenType.KEYWORD, 'end')
        return IfNode(condition, then_body, else_body)

    def parse_while(self):
        # while x less than 10 do ... end
        self.consume(TokenType.KEYWORD, 'while')
        condition = self.parse_condition()
        self.consume(TokenType.KEYWORD, 'do')
        
        body = []
        while self.peek().value != 'end' and self.peek().type != TokenType.EOF:
            body.append(self.parse_statement())
        
        self.consume(TokenType.KEYWORD, 'end')
        return WhileNode(condition, body)

    def parse_repeat(self):
        # repeat 5 times ... end
        self.consume(TokenType.KEYWORD, 'repeat')
        count = self.parse_atom()
        self.consume(TokenType.KEYWORD, 'times')
        
        body = []
        while self.peek().value != 'end' and self.peek().type != TokenType.EOF:
            body.append(self.parse_statement())
        
        self.consume(TokenType.KEYWORD, 'end')
        return RepeatNode(count, body)

    def parse_condition(self):
        # x greater than 5
        # x at least 10
        # x different from "test"
        left = self.parse_atom()
        
        token = self.peek()
        op_val = ""
        
        if token.value == 'greater':
            self.consume()
            op_val = 'greater'
            if self.peek().value == 'or':
                self.consume()
                self.consume(TokenType.KEYWORD, 'equal')
                op_val = 'greater_equal'
            if self.peek().value in ['than', 'to']:
                self.consume()
        elif token.value == 'less':
            self.consume()
            op_val = 'less'
            if self.peek().value == 'or':
                self.consume()
                self.consume(TokenType.KEYWORD, 'equal')
                op_val = 'less_equal'
            if self.peek().value in ['than', 'to']:
                self.consume()
        elif token.value == 'at':
            self.consume()
            if self.peek().value == 'least':
                self.consume()
                op_val = 'greater_equal'
            elif self.peek().value == 'most':
                self.consume()
                op_val = 'less_equal'
            if self.peek().value in ['than', 'to']:
                self.consume()
        elif token.value == 'equal':
            self.consume()
            op_val = 'equal'
            if self.peek().value == 'to':
                self.consume()
        elif token.value == 'different':
            self.consume()
            self.consume(TokenType.KEYWORD, 'from')
            op_val = 'different'
        else:
            raise EazyError(f"Expected condition operator, got '{token.value}'", token.line)
            
        right = self.parse_atom()
        return ConditionNode(left, op_val, right)

# --- 6. Interpreter ---
class Interpreter:
    def __init__(self):
        self.variables = {}

    def run(self, node):
        if isinstance(node, ProgramNode):
            for stmt in node.statements:
                self.run(stmt)
        elif isinstance(node, SayNode):
            output = [str(self.evaluate(expr)) for expr in node.expressions]
            print(" ".join(output))
        elif isinstance(node, AskNode):
            val = input(node.prompt + " ")
            # Auto-convert
            try:
                if '.' in val:
                    val = float(val)
                else:
                    val = int(val)
            except:
                pass
            self.variables[node.var_name] = val
        elif isinstance(node, AssignNode):
            val = self.evaluate(node.value_node)
            self.variables[node.var_name] = val
        elif isinstance(node, IfNode):
            condition_result = self.evaluate_condition(node.condition)
            if condition_result:
                for stmt in node.then_body:
                    self.run(stmt)
            elif node.else_body:
                for stmt in node.else_body:
                    self.run(stmt)
        elif isinstance(node, WhileNode):
            while self.evaluate_condition(node.condition):
                for stmt in node.body:
                    self.run(stmt)
        elif isinstance(node, RepeatNode):
            count = self.evaluate(node.count)
            if not isinstance(count, (int, float)):
                raise EazyError(f"Repeat count must be a number, got {type(count).__name__}", 0)
            for _ in range(int(count)):
                for stmt in node.body:
                    self.run(stmt)
        else:
            raise NotImplementedError(f"No execution for {type(node)}")

    def evaluate(self, node):
        if isinstance(node, LiteralNode):
            return node.value
        elif isinstance(node, VarNode):
            if node.name not in self.variables:
                 # Line number missing in AST for nodes, need to pass it? 
                 # For now, generic error. Reference implementations often add line info to all nodes.
                 raise EazyError(f"I don't know what '{node.name}' is yet", 0)
            return self.variables[node.name]
        elif isinstance(node, BinOpNode):
            left = self.evaluate(node.left)
            right = self.evaluate(node.right)
            
            # Type check
            if isinstance(left, str) or isinstance(right, str):
                 raise EazyError(f"Cannot do math on text: {left} {node.op} {right}", 0)
            
            if node.op == 'plus': return left + right
            if node.op == 'minus': return left - right
            if node.op == 'times': return left * right
            if node.op == 'divided': 
                if right == 0: raise EazyError("Division by zero", 0)
                return left / right
        elif isinstance(node, BuiltinCallNode):
            return self.call_builtin(node.func_name, node.args)

    def evaluate_condition(self, node):
        if isinstance(node, ConditionNode):
            left = self.evaluate(node.left)
            right = self.evaluate(node.right)
            
            if node.op == 'greater':
                return left > right
            elif node.op == 'less':
                return left < right
            elif node.op == 'equal':
                return left == right
            elif node.op == 'greater_equal':
                return left >= right
            elif node.op == 'less_equal':
                return left <= right
            elif node.op == 'different':
                return left != right
            else:
                raise EazyError(f"Unknown condition operator '{node.op}'", 0)
        
        raise EazyError(f"Invalid condition type {type(node)}", 0)

    def call_builtin(self, func_name, args):
        if func_name == 'random':
            # Return random number between 1 and 100
            return random.randint(1, 100)
        elif func_name == 'clear':
            # Clear screen
            os.system('cls' if os.name == 'nt' else 'clear')
            return None
        else:
            raise EazyError(f"Unknown built-in function '{func_name}'", 0)

# --- 7. Code Generators ---
class PythonGenerator:
    def __init__(self):
        self.indent_level = 0
        self.output = []

    def indent(self):
        return "    " * self.indent_level

    def generate(self, node):
        if isinstance(node, ProgramNode):
            self.output.append("import random")
            self.output.append("import os")
            self.output.append("")
            for stmt in node.statements:
                self.generate(stmt)
            return "\n".join(self.output)
        
        elif isinstance(node, SayNode):
            parts = [self.generate_expr(expr) for expr in node.expressions]
            self.output.append(f"{self.indent()}print({', '.join(parts)})")
        
        elif isinstance(node, AskNode):
            prompt = f'"{node.prompt}"'
            self.output.append(f"{self.indent()}{node.var_name} = input({prompt} + ' ')")
            self.output.append(f"{self.indent()}try:")
            self.indent_level += 1
            self.output.append(f"{self.indent()}if '.' in {node.var_name}:")
            self.indent_level += 1
            self.output.append(f"{self.indent()}{node.var_name} = float({node.var_name})")
            self.indent_level -= 1
            self.output.append(f"{self.indent()}else:")
            self.indent_level += 1
            self.output.append(f"{self.indent()}{node.var_name} = int({node.var_name})")
            self.indent_level -= 1
            self.indent_level -= 1
            self.output.append(f"{self.indent()}except:")
            self.indent_level += 1
            self.output.append(f"{self.indent()}pass")
            self.indent_level -= 1
        
        elif isinstance(node, AssignNode):
            value = self.generate_expr(node.value_node)
            self.output.append(f"{self.indent()}{node.var_name} = {value}")
        
        elif isinstance(node, IfNode):
            condition = self.generate_condition(node.condition)
            self.output.append(f"{self.indent()}if {condition}:")
            self.indent_level += 1
            for stmt in node.then_body:
                self.generate(stmt)
            self.indent_level -= 1
            if node.else_body:
                self.output.append(f"{self.indent()}else:")
                self.indent_level += 1
                for stmt in node.else_body:
                    self.generate(stmt)
                self.indent_level -= 1
        
        elif isinstance(node, WhileNode):
            condition = self.generate_condition(node.condition)
            self.output.append(f"{self.indent()}while {condition}:")
            self.indent_level += 1
            for stmt in node.body:
                self.generate(stmt)
            self.indent_level -= 1
        
        elif isinstance(node, RepeatNode):
            count = self.generate_expr(node.count)
            self.output.append(f"{self.indent()}for _ in range(int({count})):")
            self.indent_level += 1
            for stmt in node.body:
                self.generate(stmt)
            self.indent_level -= 1

    def generate_expr(self, node):
        if isinstance(node, LiteralNode):
            if isinstance(node.value, str):
                return f'"{node.value}"'
            return str(node.value)
        elif isinstance(node, VarNode):
            return node.name
        elif isinstance(node, BinOpNode):
            left = self.generate_expr(node.left)
            right = self.generate_expr(node.right)
            ops = {'plus': '+', 'minus': '-', 'times': '*', 'divided': '/'}
            return f"({left} {ops[node.op]} {right})"
        elif isinstance(node, BuiltinCallNode):
            if node.func_name == 'random':
                return "random.randint(1, 100)"
            elif node.func_name == 'clear':
                return "os.system('cls' if os.name == 'nt' else 'clear')"
        return "None"

    def generate_condition(self, node):
        left = self.generate_expr(node.left)
        right = self.generate_expr(node.right)
        ops = {
            'greater': '>', 
            'less': '<', 
            'equal': '==',
            'greater_equal': '>=',
            'less_equal': '<=',
            'different': '!='
        }
        return f"{left} {ops[node.op]} {right}"

class JSGenerator:
    def __init__(self):
        self.indent_level = 0
        self.output = []
        self.declared_vars = set()

    def indent(self):
        return "  " * self.indent_level

    def generate(self, node):
        if isinstance(node, ProgramNode):
            self.output.append("const readline = require('readline');")
            self.output.append("const rl = readline.createInterface({")
            self.output.append("  input: process.stdin,")
            self.output.append("  output: process.stdout")
            self.output.append("});")
            self.output.append("")
            self.output.append("async function main() {")
            self.indent_level += 1
            for stmt in node.statements:
                self.generate(stmt)
            self.indent_level -= 1
            self.output.append("}")
            self.output.append("")
            self.output.append("main().then(() => rl.close());")
            return "\n".join(self.output)
        
        elif isinstance(node, SayNode):
            parts = [self.generate_expr(expr) for expr in node.expressions]
            self.output.append(f"{self.indent()}console.log({', '.join(parts)});")
        
        elif isinstance(node, AskNode):
            # JS async input is complex, simplified version
            self.output.append(f"{self.indent()}// Input: {node.var_name}")
            declaration = ""
            if node.var_name not in self.declared_vars:
                declaration = "const " # Or let, but we use Promise so const for the result is fine if not re-assigned
                # Wait, if it's re-assigned later we need let.
                # Actually, in Eazy variables are mutable.
                declaration = "let "
                self.declared_vars.add(node.var_name)
            
            self.output.append(f"{self.indent()}{declaration}{node.var_name} = await new Promise(resolve => {{")
            self.indent_level += 1
            self.output.append(f"{self.indent()}rl.question('{node.prompt} ', answer => {{")
            self.indent_level += 1
            self.output.append(f"{self.indent()}const num = parseFloat(answer);")
            self.output.append(f"{self.indent()}resolve(isNaN(num) ? answer : num);")
            self.indent_level -= 1
            self.output.append(f"{self.indent()}}});")
            self.indent_level -= 1
            self.output.append(f"{self.indent()}}});")
        
        elif isinstance(node, AssignNode):
            value = self.generate_expr(node.value_node)
            declaration = ""
            if node.var_name not in self.declared_vars:
                declaration = "let "
                self.declared_vars.add(node.var_name)
            self.output.append(f"{self.indent()}{declaration}{node.var_name} = {value};")
        
        elif isinstance(node, IfNode):
            condition = self.generate_condition(node.condition)
            self.output.append(f"{self.indent()}if ({condition}) {{")
            self.indent_level += 1
            for stmt in node.then_body:
                self.generate(stmt)
            self.indent_level -= 1
            if node.else_body:
                self.output.append(f"{self.indent()}}} else {{")
                self.indent_level += 1
                for stmt in node.else_body:
                    self.generate(stmt)
                self.indent_level -= 1
            self.output.append(f"{self.indent()}}}")
        
        elif isinstance(node, WhileNode):
            condition = self.generate_condition(node.condition)
            self.output.append(f"{self.indent()}while ({condition}) {{")
            self.indent_level += 1
            for stmt in node.body:
                self.generate(stmt)
            self.indent_level -= 1
            self.output.append(f"{self.indent()}}}")
        
        elif isinstance(node, RepeatNode):
            count = self.generate_expr(node.count)
            self.output.append(f"{self.indent()}for (let _i = 0; _i < {count}; _i++) {{")
            self.indent_level += 1
            for stmt in node.body:
                self.generate(stmt)
            self.indent_level -= 1
            self.output.append(f"{self.indent()}}}")

    def generate_expr(self, node):
        if isinstance(node, LiteralNode):
            if isinstance(node.value, str):
                return f"'{node.value}'"
            return str(node.value)
        elif isinstance(node, VarNode):
            return node.name
        elif isinstance(node, BinOpNode):
            left = self.generate_expr(node.left)
            right = self.generate_expr(node.right)
            ops = {'plus': '+', 'minus': '-', 'times': '*', 'divided': '/'}
            return f"({left} {ops[node.op]} {right})"
        elif isinstance(node, BuiltinCallNode):
            if node.func_name == 'random':
                return "Math.floor(Math.random() * 100) + 1"
            elif node.func_name == 'clear':
                return "console.clear()"
        return "null"

    def generate_condition(self, node):
        left = self.generate_expr(node.left)
        right = self.generate_expr(node.right)
        ops = {
            'greater': '>', 
            'less': '<', 
            'equal': '===',
            'greater_equal': '>=',
            'less_equal': '<=',
            'different': '!=='
        }
        return f"{left} {ops[node.op]} {right}"

# --- 8. CLI ---
def start_shell():
    print("Eazy Programming Language v2.0 - Interactive Shell")
    print("Type 'help' for info, 'exit' to quit, 'clear' to clear screen.")
    print("-" * 50)
    
    interpreter = Interpreter()
    
    while True:
        try:
            line = input(">>> ")
            if not line.strip():
                continue
                
            if line.strip().lower() == 'exit':
                break
            elif line.strip().lower() == 'help':
                print("Eazy Help:")
                print("  say \"Hello\"          - Print text")
                print("  my x is 10           - Assign variable")
                print("  if x > 5 then ... end - If statement")
                print("  exit                 - Quit shell")
                continue
            elif line.strip().lower() == 'clear':
                os.system('cls' if os.name == 'nt' else 'clear')
                continue
            
            # Handle multi-line blocks (simplistic version)
            # If line starts a block, keep reading until 'end'
            if line.strip().lower().startswith(('if ', 'while ', 'repeat ')):
                block_code = [line]
                depth = 1
                while depth > 0:
                    next_line = input("... ")
                    block_code.append(next_line)
                    if next_line.strip().lower().startswith(('if ', 'while ', 'repeat ')):
                        depth += 1
                    elif next_line.strip().lower() == 'end':
                        depth -= 1
                line = "\n".join(block_code)

            lexer = Lexer(line)
            tokens = lexer.get_tokens()
            
            parser_obj = Parser(tokens)
            ast = parser_obj.parse()
            
            interpreter.run(ast)
            
        except EOFError:
            print("\nGoodbye!")
            break
        except EazyError as e:
            print(f"Eazy Error: {e}")
        except Exception as e:
            print(f"Internal Error: {e}")

def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Eazy Programming Language v2.0',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  python eazy.py                          # Start interactive shell
  python eazy.py run program.ez           # Run an Eazy program
  python eazy.py build program.ez -t python   # Generate Python code
        '''
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    
    # Run command
    run_parser = subparsers.add_parser('run', help='Run an Eazy program')
    run_parser.add_argument('file', help='Eazy source file (.ez)')
    
    # Build command
    build_parser = subparsers.add_parser('build', help='Transpile Eazy to another language')
    build_parser.add_argument('file', help='Eazy source file (.ez)')
    build_parser.add_argument('-t', '--target', choices=['python', 'js'], required=True,
                             help='Target language')
    build_parser.add_argument('-o', '--output', help='Output file (optional)')
    
    # Check if any arguments provided
    if len(sys.argv) == 1:
        start_shell()
        return

    # Legacy support and shortcut: if no subcommand but arg is a file
    if len(sys.argv) == 2 and not sys.argv[1].startswith('-') and sys.argv[1] not in ['run', 'build']:
        args = argparse.Namespace(command='run', file=sys.argv[1])
    else:
        args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    try:
        with open(args.file, 'r') as f:
            code = f.read()
        
        lexer = Lexer(code)
        tokens = lexer.get_tokens()
        
        parser_obj = Parser(tokens)
        ast = parser_obj.parse()
        
        if args.command == 'run':
            interpreter = Interpreter()
            interpreter.run(ast)
        
        elif args.command == 'build':
            if args.target == 'python':
                generator = PythonGenerator()
                output_code = generator.generate(ast)
                
                if args.output:
                    output_file = args.output
                else:
                    output_file = args.file.replace('.ez', '.py')
                
                with open(output_file, 'w') as f:
                    f.write(output_code)
                print(f"Generated Python code: {output_file}")
            
            elif args.target == 'js':
                generator = JSGenerator()
                output_code = generator.generate(ast)
                
                if args.output:
                    output_file = args.output
                else:
                    output_file = args.file.replace('.ez', '.js')
                
                with open(output_file, 'w') as f:
                    f.write(output_code)
                print(f"Generated JavaScript code: {output_file}")
    
    except EazyError as e:
        print(f"Eazy Error: {e}")
    except FileNotFoundError:
        print(f"File not found: {args.file}")
    except Exception as e:
        print(f"Internal Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
