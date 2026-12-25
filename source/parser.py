"""Recursive-descent parser for TalkCode; constructs an AST."""
from ast_nodes import Node

class ParseError(Exception): pass

class Parser:
    def __init__(self, tokens): self.tokens=tokens; self.i=0
    def current(self): return self.tokens[self.i]
    def advance(self): t=self.current(); self.i+=1; return t
    def accept(self, *types):
        if self.current().type in types: return self.advance()
        return None
    def expect(self, typ, message=None):
        if self.current().type != typ:
            t=self.current(); raise ParseError(message or f"Syntax error at line {t.line}, column {t.column}: expected {typ}, found {t.type} ({t.value!r})")
        return self.advance()
    def parse(self):
        statements=[]
        while self.current().type != 'EOF':
            if self.accept('EOL'): continue
            statements.append(self.statement())
        return Node('Program', children=statements)
    def statement(self):
        t=self.current()
        if t.type == 'DECLARE': return self.declaration()
        if t.type == 'ASSIGN': return self.assignment()
        if t.type == 'SHOW':
            self.advance(); n=Node('Output', children=[self.expression()]); self.end_statement(); return n
        if t.type == 'ASK':
            self.advance(); name=self.expect('IDENT', 'Syntax error: ask must be followed by a variable name'); self.end_statement(); return Node('Input', name.value)
        if t.type == 'IF': return self.if_statement()
        if t.type == 'WHILE': return self.while_statement()
        raise ParseError(f"Syntax error at line {t.line}, column {t.column}: unexpected {t.type} {t.value!r} at start of statement")
    def declaration(self):
        self.advance(); name=self.expect('IDENT', 'Syntax error: yo must be followed by a variable name')
        children=[]
        if self.accept('ASSIGN'): children.append(self.expression())
        self.end_statement(); return Node('Declaration', name.value, children)
    def assignment(self):
        self.advance(); name=self.expect('IDENT', 'Syntax error: make must be followed by a variable name')
        self.expect('EQUAL', "Syntax error: assignment requires '=' after the variable name")
        if self.current().type in ('EOL','EOF'):
            t=self.current(); raise ParseError(f"Syntax error at line {t.line}, column {t.column}: missing assignment operand")
        expr=self.expression(); self.end_statement(); return Node('Assignment', name.value, [expr])
    def end_statement(self):
        if self.current().type == 'EOL': self.advance()
        elif self.current().type not in ('EOF','END_IF','END_LOOP','ELSE','ELIF'):
            t=self.current(); raise ParseError(f"Syntax error at line {t.line}, column {t.column}: expected end of line, found {t.type}")
    def block(self, terminators):
        items=[]
        while self.current().type not in terminators and self.current().type != 'EOF':
            if self.accept('EOL'): continue
            items.append(self.statement())
        return items
    def if_statement(self):
        self.advance(); branches=[]
        cond=self.expression(); self.expect('THEN', "Syntax error: conditional requires 'then' after its condition")
        self.expect('EOL', "Syntax error: put the if body on the next line")
        body=self.block({'ELIF','ELSE','END_IF'})
        branches.append(Node('IfBranch', children=[cond, Node('Block', children=body)]))
        while self.accept('ELIF'):
            c=self.expression(); self.expect('THEN', "Syntax error: 'or if' requires 'then'")
            self.expect('EOL'); b=self.block({'ELIF','ELSE','END_IF'})
            branches.append(Node('ElseIfBranch', children=[c, Node('Block', children=b)]))
        if self.accept('ELSE'):
            self.expect('EOL', "Syntax error: 'otherwise' must be followed by a new line")
            branches.append(Node('ElseBranch', children=[Node('Block', children=self.block({'END_IF'}))]))
        self.expect('END_IF', "Syntax error: conditional block is missing 'end if'")
        self.end_statement()
        return Node('If', children=branches)
    def while_statement(self):
        self.advance(); cond=self.expression(); self.expect('DO', "Syntax error: while condition requires 'do'")
        self.expect('EOL', "Syntax error: put the loop body on the next line")
        body=self.block({'END_LOOP'})
        self.expect('END_LOOP', "Syntax error: loop is missing 'end loop'")
        self.end_statement()
        return Node('While', children=[cond, Node('Block', children=body)])
    def expression(self): return self.logical_or()
    def logical_or(self):
        n=self.logical_and()
        while self.accept('OR'): n=Node('Or', children=[n,self.logical_and()])
        return n
    def logical_and(self):
        n=self.relation()
        while self.accept('AND'): n=Node('And', children=[n,self.relation()])
        return n
    def relation(self):
        n=self.additive()
        if self.current().type in ('EQ','NE','GT','LT','GE','LE'):
            op=self.advance(); n=Node('Relational', op.value, [n,self.additive()])
        return n
    def additive(self):
        n=self.multiplicative()
        while self.current().type in ('PLUS','MINUS'):
            op=self.advance(); n=Node('Binary', op.value, [n,self.multiplicative()])
        return n
    def multiplicative(self):
        n=self.unary()
        while self.current().type in ('STAR','SLASH'):
            op=self.advance(); n=Node('Binary', op.value, [n,self.unary()])
        return n
    def unary(self):
        if self.accept('NOT'): return Node('Not', children=[self.unary()])
        if self.accept('MINUS'): return Node('UnaryMinus', children=[self.unary()])
        return self.primary()
    def primary(self):
        t=self.current()
        if self.accept('NUMBER'): return Node('Number', t.value)
        if self.accept('STRING'): return Node('String', t.value)
        if self.accept('TRUE','FALSE'): return Node('Boolean', t.value.lower())
        if self.accept('IDENT'): return Node('Identifier', t.value)
        if self.accept('LPAREN'):
            n=self.expression(); self.expect('RPAREN', 'Syntax error: missing closing parenthesis'); return n
        raise ParseError(f"Syntax error at line {t.line}, column {t.column}: expected expression operand, found {t.type} ({t.value!r})")
