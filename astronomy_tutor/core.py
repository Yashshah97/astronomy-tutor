"""
Astronomy Tutor core module.

This module contains the main domain logic of the Astronomy Flashcard Tutor.
It provides public entry points for creating and managing flashcards, as well as
tracking progress.
"""

class Flashcard:
    """Represents a single flashcard with question and answer."""
    def __init__(self, question, answer):
        self.question = question
        self.answer = answer
        self.last_reviewed = None

    @property
    def due(self):
        if not self.last_reviewed:
            return 0
        import time
        return int(time.time()) - self.last_reviewed


class Tutor:
    """Manages a collection of flashcards and tracks progress."""
    def __init__(self):
        self.flashcards = []
        self.progress = {}

    def add_flashcard(self, question, answer):
        """Adds a new flashcard to the tutor's collection."""
        card = Flashcard(question, answer)
        self.flashcards.append(card)
        return card

    def review_flashcard(self, index):
        """Reviews a flashcard and updates its last reviewed timestamp."""
        card = self.flashcards[index]
        card.last_reviewed = int(time.time())
        self.progress[index] = card.due
        return card


def main():
    # Example usage:
    tutor = Tutor()
    card1 = tutor.add_flashcard("What is the brightest star in Orion?", "Betelgeuse")
    card2 = tutor.add_flashcard("What is the farthest human-made object from Earth?", "Voyager 1")

    print(tutor.review_flashcard(0))  # Review first flashcard
    print(tutor.review_flashcard(1))  # Review second flashcard


if __name__ == "__main__":
    main()
