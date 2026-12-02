import sys
from PyQt6.QtWidgets import QApplication, QMainWindow
from voting_gui import Ui_MainWindow

class VotingApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.jane_votes = 0
        self.john_votes = 0
        self.ui.submitButton.clicked.connect(self.submit_vote)

    def submit_vote(self):
        voter_id = self.ui.idInput.text().strip()
        if voter_id == "":
            self.ui.messageLabel.setText("Please enter an ID")
            self.ui.messageLabel.setStyleSheet("color: red")
        elif not self.ui.johanRadio.isChecked() and not self.ui.johnRadio.isChecked():
            self.ui.messageLabel.setText("Select a candidate")
            self.ui.messageLabel.setStyleSheet("color: red")
        else:
            if self.ui.johanRadio.isChecked():
                candidate = "Jane"
                self.jane_votes += 1
            else:
                candidate = "John"
                self.john_votes += 1
            self.ui.messageLabel.setText("Voted for " + candidate)
            self.ui.messageLabel.setStyleSheet("color: green")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VotingApp()
    window.show()
    sys.exit(app.exec())
