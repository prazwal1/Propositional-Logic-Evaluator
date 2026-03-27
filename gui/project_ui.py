# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Project UI.ui'
##
## Created by: Qt User Interface Compiler version 6.11.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, QPushButton,
    QSizePolicy, QTextBrowser, QTextEdit, QWidget)

class Ui_mainWindow(object):
    def setupUi(self, mainWindow):
        if not mainWindow.objectName():
            mainWindow.setObjectName(u"mainWindow")
        mainWindow.resize(418, 337)
        self.centralwidget = QWidget(mainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.INPUT = QTextEdit(self.centralwidget)
        self.INPUT.setObjectName(u"INPUT")
        self.INPUT.setGeometry(QRect(20, 70, 361, 31))
        self.INPUT.setOverwriteMode(False)
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(30, 10, 351, 41))
        font = QFont()
        font.setPointSize(20)
        self.label.setFont(font)
        self.TRUE = QPushButton(self.centralwidget)
        self.TRUE.setObjectName(u"TRUE")
        self.TRUE.setGeometry(QRect(20, 120, 81, 26))
        self.TRUE.setAutoFillBackground(True)
        self.FALSE = QPushButton(self.centralwidget)
        self.FALSE.setObjectName(u"FALSE")
        self.FALSE.setGeometry(QRect(120, 120, 81, 26))
        self.FALSE.setAutoFillBackground(True)
        self.AND = QPushButton(self.centralwidget)
        self.AND.setObjectName(u"AND")
        self.AND.setGeometry(QRect(220, 120, 81, 26))
        self.AND.setAutoFillBackground(True)
        self.OR = QPushButton(self.centralwidget)
        self.OR.setObjectName(u"OR")
        self.OR.setGeometry(QRect(320, 120, 81, 26))
        self.OR.setAutoFillBackground(True)
        self.EVAL = QPushButton(self.centralwidget)
        self.EVAL.setObjectName(u"EVAL")
        self.EVAL.setGeometry(QRect(170, 170, 81, 26))
        self.EVAL.setAutoFillBackground(True)
        self.PREF = QPushButton(self.centralwidget)
        self.PREF.setObjectName(u"PREF")
        self.PREF.setGeometry(QRect(70, 170, 81, 26))
        self.PREF.setAutoFillBackground(True)
        self.OUTPUT = QTextBrowser(self.centralwidget)
        self.OUTPUT.setObjectName(u"OUTPUT")
        self.OUTPUT.setGeometry(QRect(70, 250, 256, 31))
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(70, 220, 61, 31))
        font1 = QFont()
        font1.setPointSize(15)
        font1.setBold(True)
        self.label_2.setFont(font1)
        self.CLS = QPushButton(self.centralwidget)
        self.CLS.setObjectName(u"CLS")
        self.CLS.setGeometry(QRect(270, 170, 81, 26))
        self.CLS.setAutoFillBackground(True)
        self.ERROR = QLabel(self.centralwidget)
        self.ERROR.setObjectName(u"ERROR")
        self.ERROR.setGeometry(QRect(70, 290, 311, 31))
        font2 = QFont()
        font2.setPointSize(13)
        self.ERROR.setFont(font2)
        self.RESULT = QLabel(self.centralwidget)
        self.RESULT.setObjectName(u"RESULT")
        self.RESULT.setGeometry(QRect(140, 220, 141, 31))
        font3 = QFont()
        font3.setPointSize(15)
        self.RESULT.setFont(font3)
        mainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(mainWindow)

        QMetaObject.connectSlotsByName(mainWindow)
    # setupUi

    def retranslateUi(self, mainWindow):
        mainWindow.setWindowTitle(QCoreApplication.translate("mainWindow", u"Propositional Logic Evaluator", None))
        self.INPUT.setHtml(QCoreApplication.translate("mainWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p></body></html>", None))
        self.label.setText(QCoreApplication.translate("mainWindow", u"Propositional Logic Evaluator", None))
        self.TRUE.setText(QCoreApplication.translate("mainWindow", u"t", None))
        self.FALSE.setText(QCoreApplication.translate("mainWindow", u"f", None))
        self.AND.setText(QCoreApplication.translate("mainWindow", u"^", None))
        self.OR.setText(QCoreApplication.translate("mainWindow", u"v", None))
        self.EVAL.setText(QCoreApplication.translate("mainWindow", u"Evaluate", None))
        self.PREF.setText(QCoreApplication.translate("mainWindow", u"Prefix", None))
        self.label_2.setText(QCoreApplication.translate("mainWindow", u"Result:", None))
        self.CLS.setText(QCoreApplication.translate("mainWindow", u"Clear", None))
        self.ERROR.setText("")
        self.RESULT.setText("")
    # retranslateUi

