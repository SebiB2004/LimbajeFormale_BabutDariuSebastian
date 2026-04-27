import sys
from lexer import MiniLangLexer
from parser import MiniLangParser
from astNodes import *

class Evaluator:
    def __init__(self):
        self.variables = {}

    def evaluate(self, node):
        if isinstance(node, Program):
            for stmt in node.statements:
                self.evaluate(stmt)
                
        elif isinstance(node, Block):
            for stmt in node.statements:
                self.evaluate(stmt)
                
        elif isinstance(node, VarDecl):
            self.variables[node.name] = 0 
            
        elif isinstance(node, Assign):
            self.variables[node.name] = self.evaluate(node.expr)
            
        elif isinstance(node, Print):
            val = self.evaluate(node.expr)
            print(f"OUTPUT: {val}")
            
        elif isinstance(node, If):
            if self.evaluate(node.condition):
                self.evaluate(node.body)
                
        elif isinstance(node, While):
            while self.evaluate(node.condition):
                self.evaluate(node.body)
                
        elif isinstance(node, BinOp):
            left = self.evaluate(node.left)
            right = self.evaluate(node.right)
            
            if node.op == '+': return left + right
            if node.op == '-': return left - right
            if node.op == '*': return left * right
            if node.op == '%': return left % right
            if node.op == '>': return left > right
            if node.op == '<': return left < right
            if node.op == '>=': return left >= right
            if node.op == '<=': return left <= right
            if node.op == '==': return left == right
            if node.op == '!=': return left != right
            if node.op == '&&': return left and right
            if node.op == '||': return left or right
            if node.op == '/':
                if right == 0:
                    print("Impartire cu 0 - Eroare")
                    sys.exit(1)
                return left / right
            
        elif isinstance(node, Literal):
            return node.value
            
        elif isinstance(node, Var):
            if node.name not in self.variables:
                print(f"Variabila '{node.name}' este folosita inainte de a primi o valoare.")
                sys.exit(1)
            return self.variables[node.name]


def compile_and_run(file_path):
    try:
        with open(file_path, 'r') as f:
            code = f.read()

        lexer = MiniLangLexer()
        parser = MiniLangParser()
        
        tokens = lexer.tokenize(code)

        ast = parser.parse(tokens)
        
        if ast is None:
            print("Nu s-a putut genera arborele AST.")
            return
        
        def optimize(node): # constant folding
            if isinstance(node, BinOp):
                node.left = optimize(node.left)
                node.right = optimize(node.right)
                if isinstance(node.left, Literal) and isinstance(node.right, Literal):
                    if node.op == '+': return Literal(node.left.value + node.right.value)
                    if node.op == '*': return Literal(node.left.value * node.right.value)
                    if node.op == '-' : return Literal(node.left.value - node.right.value)
            return node
        
        ast = optimize(ast)

        def check_semantics(node):
            if isinstance(node, Program):
                for stmt in node.statements: check_semantics(stmt)
            elif isinstance(node, BinOp):
                check_semantics(node.left)
                check_semantics(node.right)
                if node.op == '/' and isinstance(node.right, Literal) and node.right.value == 0:
                    print("Impartire la zero - Eroare.")
                    sys.exit(1)

        check_semantics(ast)

        evaluator = Evaluator()
        evaluator.evaluate(ast)
        
    except FileNotFoundError:
        print(f"Eroare: Fisierul '{file_path}' nu a fost gasit.")

if __name__ == '__main__':     
    compile_and_run('test.ml')