"""
Flashcard model and logic.

This module defines the Flashcard class and its associated methods for creating,
manipulating, and tracking flashcards.
"""

class Flashcard:
    """
    Represents a single flashcard with question, answer, and metadata.

    Attributes:
        question (str): The question or prompt on the card.
        answer (str): The answer to the question.
        created_at (float): Timestamp when the card was created.
        last_reviewed_at (float): Timestamp of last review.
        due_date (float): Scheduled date for next review.
    """

    def __init__(self, question, answer):
        """
        Initializes a new flashcard.

        Args:
            question (str): The question or prompt on the card.
            answer (str): The answer to the question.
        """
        self.question = question
        self.answer = answer
        self.created_at = float(time.time())
        self.last_reviewed_at = 0.0
        self.due_date = 0.0

    def review(self):
        """
        Marks the card as reviewed and updates its due date.
        """
        self.last_reviewed_at = float(time.time())
        self.due_date = self.created_at + (2 ** (int((time.time() - self.created_at) / 86400))) * 86400

def create_flashcard(question, answer):
    """
    Creates a new flashcard.

    Args:
        question (str): The question or prompt on the card.
        answer (str): The answer to the question.

    Returns:
        Flashcard: A new instance of the Flashcard class.
    """
    return Flashcard(question, answer)
