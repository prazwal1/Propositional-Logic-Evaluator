from sly import Parser
from .lexer import LogicLexer
from .ast_structs import BinOp, Bool



# Grammar
# E -> E ^ E 
# E -> E v E 
# E -> t 
# E -> f

class LogicParser(Parser):
    tokens = LogicLexer.tokens
    
    # We define precedence which changes our grammar to unambigious form:
    # E -> E v T 
    # E -> T
    # T -> T ^ F
    # T -> F
    # F -> t | f
    
    precedence = (
        ('left', OR), 
        ('left', AND),
    )
    
    
    @_('E AND E')
    def E(self,p):
        return BinOp('^', p.E0, p.E1)
    
    @_('E OR E')
    def E(self, p):
        return BinOp('v', p.E0, p.E1)

    @_('TRUE')
    def E(self, p):
        return Bool(True)

    @_('FALSE')
    def E(self, p):
        return Bool(False)
    
    # Adding error handling for invalid tokens
    def error(self, p):
        if p:
            raise SyntaxError(f"Syntax error at line {p.lineno}, token={p.type}")
        else:
            raise SyntaxError("Syntax error at EOF")