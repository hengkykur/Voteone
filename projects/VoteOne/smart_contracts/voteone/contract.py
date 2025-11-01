from algopy import ARC4Contract, UInt64, String, Account, Txn, GlobalState
from algopy.arc4 import abimethod


class Voteone(ARC4Contract):
    def __init__(self) -> None:
        # Initialize vote counters
        self.votes_a = GlobalState(UInt64(0))
        self.votes_b = GlobalState(UInt64(0))
        # Store contract owner
        self.owner = GlobalState(Txn.sender)

    @abimethod()
    def vote(self, candidate: String) -> String:
        """Vote for a candidate (A or B)"""
        # Validate candidate choice
        if candidate == String("A"):
            self.votes_a.value = self.votes_a.value + UInt64(1)
            return String("Success: Vote recorded for Candidate A")
        elif candidate == String("B"):
            self.votes_b.value = self.votes_b.value + UInt64(1)
            return String("Success: Vote recorded for Candidate B")
        else:
            return String("Error: Invalid candidate! Choose 'A' or 'B'")

    @abimethod()
    def get_vote_count_a(self) -> UInt64:
        """Return vote count for Candidate A"""
        return self.votes_a.value
        
    @abimethod()
    def get_vote_count_b(self) -> UInt64:
        """Return vote count for Candidate B"""
        return self.votes_b.value

    @abimethod()
    def get_total_votes(self) -> UInt64:
        """Return total number of votes cast"""
        return self.votes_a.value + self.votes_b.value

    @abimethod()
    def reset_votes(self) -> String:
        """Reset all votes (owner only)"""
        if Txn.sender != self.owner.value:
            return String("Error: Only owner can reset votes")
        
        self.votes_a.value = UInt64(0)
        self.votes_b.value = UInt64(0)
        return String("Success: Votes reset by owner")

    @abimethod()
    def hello(self, name: String) -> String:
        """Test function"""
        return String("Hello, ") + name

