import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from gui.project_ui import Ui_mainWindow 
from PySide6.QtGui import QIcon
from src.lexer import LogicLexer
from src.parser import LogicParser
from src.evaluator import eval_ast
from src.prefix import to_prefix

class MyWindow(QMainWindow, Ui_mainWindow):
    def __init__(self):
        super().__init__()
        # 1. Setup the UI layout
        self.setupUi(self)
        self.ERROR.setStyleSheet("color: red;")
        self.TRUE.clicked.connect(self.handle_true_click)
        self.FALSE.clicked.connect(self.handle_false_click)
        self.AND.clicked.connect(self.handle_and_click)
        self.OR.clicked.connect(self.handle_or_click)
        self.EVAL.clicked.connect(self.handle_eval_click)
        self.PREF.clicked.connect(self.handle_pref_click)
        self.CLS.clicked.connect(self.handle_cls_click)


    def handle_true_click(self):
        self.INPUT.insertPlainText('t')
        
    def handle_false_click(self):
        self.INPUT.insertPlainText('f')
    
    def handle_and_click(self):
        self.INPUT.insertPlainText(' ^ ')
    
    def handle_or_click(self):
        self.INPUT.insertPlainText(' v ')
        
    def handle_cls_click(self):
        self.INPUT.clear()
        self.OUTPUT.clear()
        self.ERROR.setText("")  # Clear previous error 
        self.RESULT.setText("")  # Clear previous result label
        
    def handle_eval_click(self):   
        self.ERROR.setText("")  # Clear previous error 
        self.RESULT.setText("")  # Clear previous result label
        self.OUTPUT.clear()  # Clear previous output
        lexer = LogicLexer()
        parser = LogicParser()
        expr = self.INPUT.toPlainText()
        if not expr.strip():
            self.ERROR.setText("Error: Empty Expression")
            return
        try:
            ast = parser.parse(lexer.tokenize(expr))
            result = eval_ast(ast)
            self.RESULT.setText("Evaluation")
            self.OUTPUT.setText(result)
        except Exception as e:
            self.ERROR.setText(f"Error: Invalid Expression")
    
    def handle_pref_click(self):
        self.ERROR.setText("")  # Clear previous error 
        self.RESULT.setText("")  # Clear previous result label
        self.OUTPUT.clear()  # Clear previous output
        lexer = LogicLexer()
        parser = LogicParser()
        expr = self.INPUT.toPlainText()
        if not expr.strip():
            self.ERROR.setText("Error: Empty Expression")
            return
        try:
            ast = parser.parse(lexer.tokenize(expr))
            prefix_expr = to_prefix(ast)
            self.RESULT.setText("Prefix Notation")
            self.OUTPUT.setText(prefix_expr)
        except Exception as e:
            self.ERROR.setText(f"Error: Invalid Expression")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon("assets/icon.ico"))
    window = MyWindow()
    window.show()
    sys.exit(app.exec())
