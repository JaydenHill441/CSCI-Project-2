from PyQt6.QtWidgets import *
from gui import Ui_GradeAverageCalculator
import csv

class Logic(QMainWindow, Ui_GradeAverageCalculator):

    name = ""
    attempts = 0
    count = 0
    grade_list = []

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
        self.input_name.setFocus()

        self.Start_button.clicked.connect(lambda : self.start())
        self.Next_button.clicked.connect(lambda : self.next())
        self.Submit_button.clicked.connect(lambda : self.submit())
        self.Reset_button.clicked.connect(lambda : self.reset())

    def start(self):
        try:
            self.name = self.input_name.text().strip()
            if not self.name.isalnum():
                raise TypeError
            self.attempts = int(self.input_attempts.text().strip())  #add restrictions to input
            self.input_name.setEnabled(False)
            self.input_attempts.setEnabled(False)
            if self.attempts >= 4:
                for i in range(4):
                    self.label_list[i].show()
                    self.input_list[i].show()
                self.Start_button.hide()
                if self.attempts > 4:
                    self.Next_button.show()
                else:
                    self.Submit_button.show()
            else:
                for i in range(self.attempts):
                    self.label_list[i].show()
                    self.input_list[i].show()
                self.Start_button.hide()
                self.Submit_button.show()
            self.error_label.setText("Enter in decimal values")
            self.attempts -= 4
        except ValueError:
            self.input_attempts.clear()
            self.error_label.setText("Enter decimal values")
        except TypeError:
            self.input_name.clear()
            self.error_label.setText("Enter Alphanumeric name")


    def next(self):
        for i in range(4):
            self.grade_list.append(self.input_list[i].text())
            self.input_list[i].clear()
            self.input_list[i].hide()
            self.label_list[i].hide()
        self.count += 1
        for i in range(4):
            self.label_list[i].setText(f"Grade {(4 * self.count) + i + 1}:")
        if self.attempts <= 4:
            if self.attempts < 4:
                for i in range(self.attempts):
                    self.input_list[i].show()
                    self.label_list[i].show()
            self.Next_button.hide()
            self.Submit_button.show()
        else:
            for i in range(4):
                self.input_list[i].show()
                self.label_list[i].show()
            self.attempts -= 4

    def submit(self):
        for i in range(self.attempts):
            self.grade_list.append(self.input_list[i].text())
        try:
            with open("grades.csv" , 'r') as file:
                reader = csv.reader(file)
        except FileNotFoundError:
            with open("grades.csv" , 'w' , newline="") as file:
                writer = csv.writer(file , delimiter=",")
                writer.writerow(["Name", "Grades", "Average"])
        with open("grades.csv", 'a' , newline="") as file:
            writer = csv.writer(file, delimiter=",")
            average = 0
            for i in self.grade_list:
                average += float(i)
            average /= len(self.grade_list)
            writer.writerow([self.name, self.grade_list, average])
        self.error_label.setText("Success")
        self.reset()

    def reset(self):
        for i in range(4):
            self.label_list[i].hide()
            self.label_list[i].setText(f"Grade {i + 1}:")
            self.input_list[i].hide()
            self.input_list[i].clear()
        self.input_name.setEnabled(True)
        self.input_name.clear()
        self.input_attempts.setEnabled(True)
        self.input_attempts.clear()
        self.Next_button.hide()
        self.Submit_button.hide()
        self.Start_button.show()
        self.input_name.setFocus()
        self.name = ""
        self.attempts = 0
        self.count = 0
        self.grade_list = []