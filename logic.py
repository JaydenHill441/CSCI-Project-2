from PyQt6.QtWidgets import *
from gui import Ui_GradeAverageCalculator
import csv

class Logic(QMainWindow, Ui_GradeAverageCalculator):

    name = ""
    attempts = 0
    count = 0
    grade_list = []

    def __init__(self) -> None:
        """
        Sets up lists: label_list, input_list
        Sets up all buttons used in gui
        """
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

    def start(self) -> None:
        """
        Takes data name and attempts fields from gui and uses attempts number
        To set up the amount of grades user needs to input
        All data entered is restricted to only allow valid input
        With proper error message if incorrect data is input
        """
        try:
            self.name = self.input_name.text().strip()
            if not self.name.isalnum():
                raise TypeError
            self.attempts = int(self.input_attempts.text().strip())
            self.input_name.setEnabled(False)
            self.input_attempts.setEnabled(False)
            if self.attempts >= 4:
                for i in range(4):
                    self.label_list[i].show()
                    self.input_list[i].show()
                self.Start_button.hide()
                if self.attempts > 4:
                    self.Next_button.show()
                    self.attempts -= 4
                else:
                    self.Submit_button.show()
            else:
                for i in range(self.attempts):
                    self.label_list[i].show()
                    self.input_list[i].show()
                self.Start_button.hide()
                self.Submit_button.show()
            self.error_label.setText("Enter numerical values")
            self.error_label.setStyleSheet("")
        except ValueError:
            self.input_attempts.clear()
            self.error_label.setText("Enter an integer")
            self.error_label.setStyleSheet("color: red;")
            self.input_attempts.setFocus()
        except TypeError:
            self.input_name.clear()
            self.error_label.setText("Enter alphanumeric name")
            self.error_label.setStyleSheet("color: red;")
            self.input_name.setFocus()


    def next(self) -> None:
        """
        Only used if attempts entered is greater than 4
        Will cycle displaying four grade inputs at a time until all grades are entered
        All data entered is restricted to only allow valid input
        With proper error message if incorrect data is input
        """
        try:
            for i in range(4):
                if float(self.input_list[i].text()) < 0 or float(self.input_list[i].text()) > 100:
                    raise TypeError
                else:
                    self.grade_list.append(float(self.input_list[i].text()))
            for i in range(4):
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
        except ValueError:
            self.error_label.setText("Enter Numeric Values")
            self.error_label.setStyleSheet("color: red;")
        except TypeError:
            self.error_label.setText("Grade Values Cannot Be Below 0 Or Above 100")
            self.error_label.setStyleSheet("color: red;")

    def submit(self) -> None:
        """
        Will run when all grades are input
        Will save name, grade list, and average to grades.csv
        If grades.csv does not exist will create header row first before saving data
        All data entered is restricted to only allow valid input
        With proper error message if incorrect data is input
        """
        try:
            for i in range(self.attempts):
                if float(self.input_list[i].text()) < 0 or float(self.input_list[i].text()) > 100:
                    raise TypeError
            for i in range(self.attempts):
                self.grade_list.append(float(self.input_list[i].text()))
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
                    average += i
                average = f"{average / len(self.grade_list):.2f}"
                writer.writerow([self.name, self.grade_list, average])
            self.error_label.setText("Success")
            self.error_label.setStyleSheet("color: green;")
            self.reset()
        except ValueError:
            self.error_label.setText("Enter Numeric Values")
            self.error_label.setStyleSheet("color: red;")
        except TypeError:
            self.error_label.setText("Grade Values Cannot Be Below 0 Or Above 100")
            self.error_label.setStyleSheet("color: red;")
        except ZeroDivisionError:
            self.error_label.setText("Enter Values")
            self.error_label.setStyleSheet("color: red;")

    def reset(self) -> None:
        """
        Used when data is submitted or user clicks reset button
        Will reset gui to a state that is identical to the initial start state
        Unless data was submitted previously where error message at bottom of gui will remain 'Success'
        """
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
        if self.error_label.text() == "Success":
            pass
        else:
            self.error_label.setText("Enter in a student's name and an integer")
            self.error_label.setStyleSheet("")