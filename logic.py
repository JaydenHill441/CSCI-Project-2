from PyQt6.QtWidgets import *
from gui import Ui_GradeAverageCalculator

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

        self.Start_button.clicked.connect(lambda : self.start())
        self.Next_button.clicked.connect(lambda : self.next())

    def start(self):
        name = self.input_name.text()
        attempts = self.input_attempts.text().int() #add restrictions
        scores = []
        # label_list = [self.label_grade_1, self.label_grade_2, self.label_grade_3, self.label_grade_4]
        # input_list = [self.input_grade_1, self.input_grade_2, self.input_grade_3, self.input_grade_4]
        if attempts >= 4:
            self.label_grade_1.show()
            self.label_grade_2.show()
            self.label_grade_3.show()
            self.label_grade_4.show()
            self.input_grade_1.show()
            self.input_grade_2.show()
            self.input_grade_3.show()
            self.input_grade_4.show()
            if attempts > 4:
                self.Start_button.hide()
                self.Next_button.show()
        else:
            for i in range(attempts):
                self.label_list[i].show()
                self.input_list[i].show()


    def next(self):
        pass