from sly import Lexer

class LogicLexer(Lexer):
    tokens = { TRUE, FALSE, AND, OR }
    ignore = ' \t'

    TRUE  = r't'
    FALSE = r'f'
    AND   = r'\^'
    OR    = r'v'