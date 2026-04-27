from sly import Parser
from lexer import MiniLangLexer
from astNodes import *

class MiniLangParser(Parser):
    tokens = MiniLangLexer.tokens

    @_('statements')
    def program(self, p):
        return Program(p.statements)

    @_('statement statements')
    def statements(self, p):
        return [p.statement] + p.statements

    @_('empty')
    def statements(self, p):
        return []

    @_('LBRACE statements RBRACE')
    def statement(self, p):
        return Block(p.statements)

    @_('IF LPAREN expr RPAREN statement')
    def statement(self, p):
        return If(p.expr, p.statement)

    @_('WHILE LPAREN expr RPAREN statement')
    def statement(self, p):
        return While(p.expr, p.statement)

    @_('INT ID SEMI',
       'FLOAT ID SEMI',
       'BOOL ID SEMI')
    def statement(self, p):
        return VarDecl(p[0], p.ID)

    @_('ID ASSIGN expr SEMI')
    def statement(self, p):
        return Assign(p.ID, p.expr)

    @_('PRINT LPAREN expr RPAREN SEMI')
    def statement(self, p):
        return Print(p.expr)

    @_('or_expr')
    def expr(self, p):
        return p.or_expr
    
    @_('or_expr OR and_expr','and_expr')
    def or_expr(self, p):
        if len(p) == 3:
            return BinOp(p.or_expr, p.OR, p.and_expr)
        return p.and_expr
    
    @_('and_expr AND rel_expr',
   'rel_expr')
    def and_expr(self, p):
        if len(p) == 3:
            return BinOp(p.and_expr, p.AND, p.rel_expr)
        return p.rel_expr
    
    @_('rel_expr GT add_expr',
   'rel_expr LT add_expr',
   'rel_expr GE add_expr',
   'rel_expr LE add_expr',
   'rel_expr EQ add_expr',
   'rel_expr NE add_expr',
   'add_expr')
    def rel_expr(self, p):
        if len(p) == 3:
            return BinOp(p.rel_expr, p[1], p.add_expr)
        return p.add_expr
    
    @_('add_expr PLUS mul_expr',
   'add_expr MINUS mul_expr',
   'mul_expr')
    def add_expr(self, p):
        if len(p) == 3:
            return BinOp(p.add_expr, p[1], p.mul_expr)
        return p.mul_expr
    
    @_('mul_expr TIMES primary',
   'mul_expr DIVIDE primary',
   'mul_expr MOD primary',
   'primary')
    def mul_expr(self, p):
        if len(p) == 3:
            return BinOp(p.mul_expr, p[1], p.primary)
        return p.primary
    
    @_('NOT primary')
    def primary(self, p):
        return BinOp(None, '!', p.primary)

    @_('INT_VAL')
    def primary(self, p):
        return Literal(p.INT_VAL)

    @_('FLOAT_VAL')
    def primary(self, p):
        return Literal(p.FLOAT_VAL)

    @_('BOOL_VAL')
    def primary(self, p):
        return Literal(p.BOOL_VAL)

    @_('ID')
    def primary(self, p):
        return Var(p.ID)

    @_('LPAREN expr RPAREN')
    def primary(self, p):
        return p.expr

    @_('')
    def empty(self, p):
        pass