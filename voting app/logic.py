import csv
import os

class VotingLogic:
    """
    This class handles the voting system, checks voter information, and keeps track of vote while also hiding the data
    """
    def __init__(self, filename: str = "votes.csv") -> None:
        """Set up the candidates, vote counts, and voter IDs, then load any saved votes."""
        self.filename = filename
        self.__candidates = ["Jane", "Johan"]
        self.__votes = {"Jane": 0, "Johan": 0}
        self.__voter_ids = []
        self.load_votes()

    def load_votes(self) -> None:
        """ This reads the saved votes from the CSV file and update the vote counts."""
        if not os.path.exists(self.filename):
            return
        try:
            with open(self.filename, "r", newline="") as file:
                reader = csv.reader(file)
                next(reader, None)
                for row in reader:
                    if len(row) == 2:
                        voter_id, candidate = row
                        if candidate in self.__candidates and voter_id not in self.__voter_ids:
                            self.__voter_ids.append(voter_id)
                            self.__votes[candidate] += 1
        except (OSError, csv.Error):
            pass

    def submit_vote(self, voter_id: str, candidate: str) -> str:
        """Check the voter ID and candidate, then save the vote if everything is valid."""
        voter_id = voter_id.strip()
        if not voter_id:
            return "Enter voter ID."
        if not voter_id.isdigit():
            return "Numbers only."
        if voter_id in self.__voter_ids:
            return "ID already used."
        if candidate not in self.__candidates:
            return "Select a valid candidate."
        try:
            file_exists = os.path.exists(self.filename)
            with open(self.filename, "a", newline="") as file:
                writer = csv.writer(file)
                if not file_exists or os.path.getsize(self.filename) == 0:
                    writer.writerow(["Voter ID", "Candidate"])
                writer.writerow([voter_id, candidate])
            self.__voter_ids.append(voter_id)
            self.__votes[candidate] += 1
            return "Vote submitted!"
        except (OSError, csv.Error):
            return "Unable to save vote."
    def get_results(self) -> dict[str, int]:
        """Returns the number of votes each candidate has received."""
        return self.__votes.copy()

    def get_total_votes(self) -> int:
        """Adds up all the votes and return the total number of votes."""
        return sum(self.__votes.values())
