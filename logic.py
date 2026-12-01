from PyQt6.QtWidgets import *
from gui import GradeAverageCalculator

class Logic(QMainWindow, GradeAverageCalculator):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.button_save.clicked.connect(lambda : self.submit())

    def submit(self):
        pass
