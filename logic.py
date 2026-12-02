from PyQt6.QtWidgets import *
from gui import Ui_GradeAverageCalculator

"""
Add "Clear" button
"""

class Logic(QMainWindow, Ui_GradeAverageCalculator):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.label_list = [self.label_grade_1, self.label_grade_2, self.label_grade_3, self.label_grade_4]
        for i in self.label_list:
            i.hide()

        self.input_list = [self.input_grade_1, self.input_grade_2, self.input_grade_3, self.input_grade_4]
        for i in self.input_list:
            i.hide()

        self.Next_button.hide()
        self.Submit_button.hide()

        self.Start_button.clicked.connect(lambda : self.start())
        self.Next_button.clicked.connect(lambda : self.next())
        self.Submit_button.clicked.connect(lambda : self.submit())
        self.Reset_button.clicked.connect(lambda : self.reset())

    def start(self):
        name = self.input_name.text().strip()
        attempts = int(self.input_attempts.text().strip())#add restrictions
        scores = []
        self.input_name.setEnabled(False)
        self.input_attempts.setEnabled(False)
        if attempts >= 4:
            self.label_grade_1.show()
            self.label_grade_2.show()
            self.label_grade_3.show()
            self.label_grade_4.show()
            self.input_grade_1.show()
            self.input_grade_2.show()
            self.input_grade_3.show()
            self.input_grade_4.show()
            self.Start_button.hide()
            if attempts > 4:
                self.Next_button.show()
            else:
                self.Submit_button.show()
        else:
            for i in range(attempts):
                self.label_list[i].show()
                self.input_list[i].show()
            self.Start_button.hide()
            self.Submit_button.show()
        self.error_label.setText("Enter in decimal values")


    def next(self):
        pass

    def submit(self):
        pass

    def reset(self):
        for i in self.label_list:
            i.hide()
        for i in self.input_list:
            i.hide()
            i.clear()
        self.input_name.setEnabled(True)
        self.input_name.clear()
        self.input_attempts.setEnabled(True)
        self.input_attempts.clear()
        self.error_label.setText("Enter in a student's name and an integer")
        self.Next_button.hide()
        self.Submit_button.hide()
        self.Start_button.show()