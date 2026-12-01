from PyQt6.QtWidgets import *
from gui import Ui_GradeAverageCalculator

class Logic(QMainWindow, Ui_GradeAverageCalculator):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.label_grade_1.hide()
        self.label_grade_2.hide()
        self.label_grade_3.hide()
        self.label_grade_4.hide()

        self.input_grade_1.hide()
        self.input_grade_2.hide()
        self.input_grade_3.hide()
        self.input_grade_4.hide()

        self.Submit_button.clicked.connect(lambda : self.submit())

    def submit(self):
        name = self.input_name.text()
        attempts = self.input_attempts.text()
        print("iugwb")
