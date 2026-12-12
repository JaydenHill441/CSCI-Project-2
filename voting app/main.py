import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox
from voting_gui import Ui_MainWindow
from logic import VotingLogic

class VotingApp(QMainWindow):
    """This function controls the voting application's user interface."""
    def __init__(self) -> None:
        """the GUI and its buttons."""
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.logic = VotingLogic()
        self.ui.submitButton.clicked.connect(self.submit_vote)
        self.ui.ResultsButton.clicked.connect(self.show_results)

    def submit_vote(self) -> None:
        """This for the Submit button display the result and also wiping past data."""
        voter_id = self.ui.idInput.text()
        if self.ui.janeButton.isChecked():
            candidate = "Jane"
        elif self.ui.johanRadio.isChecked():
            candidate = "Johan"
        else:
            candidate = ""
        message = self.logic.submit_vote(voter_id, candidate)
        self.ui.messageLabel.setText(message)
        if message == "Vote submitted!":
            self.ui.messageLabel.setStyleSheet("color: green;")
            self.ui.idInput.clear()
            self.ui.janeButton.setAutoExclusive(False)
            self.ui.johanRadio.setAutoExclusive(False)
            self.ui.janeButton.setChecked(False)
            self.ui.johanRadio.setChecked(False)
            self.ui.janeButton.setAutoExclusive(True)
            self.ui.johanRadio.setAutoExclusive(True)
        else:
            self.ui.messageLabel.setStyleSheet("color: red;")

    def show_results(self) -> None:
        """ Displays the vote counts, total votes and also the winning candidate."""
        results = self.logic.get_results()
        total = self.logic.get_total_votes()
        message = ""
        for candidate, votes in results.items():
            message += f"{candidate}: {votes} votes\n"
        message += f"\nTotal votes: {total}"
        if total == 0:
            message += "\nNo votes yet."
        elif results["Jane"] > results["Johan"]:
            message += "\nWinner: Jane!"
        elif results["Johan"] > results["Jane"]:
            message += "\nWinner: Johan!"
        else:
            message += "\nIt's a tie!"
        QMessageBox.information(self, "Voting Results", message)
def main() -> None:
    """Starts the voting application."""
    app = QApplication(sys.argv)
    window = VotingApp()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()