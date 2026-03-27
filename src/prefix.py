from .ast_structs import BinOp, Bool

def to_prefix(node):
    if isinstance(node, Bool):
        return 't' if node.value else 'f'

    if isinstance(node, BinOp):
        return f"{node.op} {to_prefix(node.left)} {to_prefix(node.right)}"
