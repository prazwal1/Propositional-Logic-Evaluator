from .ast_structs import BinOp, Bool


def eval_ast(node):
    if isinstance(node, Bool):
        return 't' if node.value else 'f'

    if isinstance(node, BinOp):
        if node.op == '^':
            return 't' if eval_ast(node.left) == 't' and eval_ast(node.right) == 't' else 'f'
        elif node.op == 'v':
            return 't' if eval_ast(node.left) == 't' or eval_ast(node.right) == 't' else 'f'
