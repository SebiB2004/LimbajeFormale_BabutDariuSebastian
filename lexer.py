from sly import Lexer

class MiniLangLexer(Lexer):
    tokens = { ID, INT_VAL, FLOAT_VAL, BOOL_VAL, 
               IF, WHILE, PRINT, 
               PLUS, MINUS, TIMES, DIVIDE, MOD,
               EQ, NE, LT, GT, LE, GE,
               AND, OR, NOT,
               ASSIGN, SEMI, LPAREN, RPAREN, LBRACE, RBRACE,
               INT, FLOAT, BOOL }
    
    ignore = ' \t'
    ignore_newline = r'\n+'

    PLUS    = r'\+'
    MINUS   = r'-'
    TIMES   = r'\*'
    DIVIDE  = r'/'
    MOD     = r'%'
    EQ      = r'=='
    NE      = r'!='
    LE      = r'<='
    GE      = r'>='
    LT      = r'<'
    GT      = r'>'
    AND     = r'&&'
    OR      = r'\|\|'
    NOT     = r'!'
    ASSIGN  = r'='
    SEMI    = r';'
    LPAREN  = r'\('
    RPAREN  = r'\)'
    LBRACE  = r'\{'
    RBRACE  = r'\}'

    ID = r'[a-zA-Z_$][a-zA-Z0-9_]*' # sablon pentru denumirea variabilelor
    ID['if'] = IF
    ID['while'] = WHILE
    ID['print'] = PRINT
    ID['int'] = INT
    ID['float'] = FLOAT
    ID['bool'] = BOOL
    ID['true'] = BOOL_VAL
    ID['false'] = BOOL_VAL

    @_(r'\d+\.\d+') # cauta numere de tip float in cod
    def FLOAT_VAL(self, t): 
        t.value = float(t.value) # convertire in valori float
        return t
    
    @_(r'\d+') # cauta numere intregi in cod
    def INT_VAL(self, t): 
        t.value = int(t.value) # convertire in valori int
        return t
    
    def error(self, t): # daca gasim eroare lexicala in cod, printam eroarea
        print(f"Eroare lexicala la linia {self.lineno}: Caracter '{t.value[0]}'")
        self.index += 1
