from PyQt6.QtWidgets import *
from gui import Ui_GradeAverageCalculator

"""
Add "Clear" button
"""

class Logic(QMainWindow, Ui_GradeAverageCalculator):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        label_list = [self.label_grade_1, self.label_grade_2, self.label_grade_3, self.label_grade_4]
        for i in label_list:
            i.hide()

        input_list = [self.input_grade_1, self.input_grade_2, self.input_grade_3, self.input_grade_4]
        for i in input_list:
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
        label_list = [self.label_grade_1, self.label_grade_2, self.label_grade_3, self.label_grade_4]
        input_list = [self.input_grade_1, self.input_grade_2, self.input_grade_3, self.input_grade_4]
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
                label_list[i].show()
                input_list[i].show()
            self.Start_button.hide()
            self.Submit_button.show()


    def next(self):
        pass

    def submit(self):
        pass

    def reset(self):
        pass