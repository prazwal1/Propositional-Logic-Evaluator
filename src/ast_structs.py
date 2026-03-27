class BinOp:
    def __init__(self, op, left, right):
        self.op = op
        self.left = left
        self.right = right
        
    def __repr__(self):
        return f"BinOp({self.op}, {self.left}, {self.right})"

class Bool:
    def __init__(self, value):
        self.value = value
        
    def __repr__(self):
        return f"Bool({self.value})"