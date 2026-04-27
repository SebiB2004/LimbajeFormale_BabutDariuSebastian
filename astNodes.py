class Program:
    def __init__(self, statements):
        self.statements = statements


class Block:
    def __init__(self, statements):
        self.statements = statements


class If:
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body


class While:
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body


class Print:
    def __init__(self, expr):
        self.expr = expr


class Assign:
    def __init__(self, name, expr):
        self.name = name
        self.expr = expr

class VarDecl:
    def __init__(self, var_type, name):
        self.var_type = var_type
        self.name = name

class BinOp:
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right


class Literal:
    def __init__(self, value):
        self.value = value


class Var:
    def __init__(self, name):
        self.name = name