"""
Spaced repetition trainer algorithm implementation.

This module provides a basic implementation of the spaced repetition algorithm,
which is used to train users on star catalogs and light curves. The algorithm
works by scheduling flashcards for review at increasingly longer intervals based
on their difficulty.
"""

import math


class Flashcard:
    """Represents a single flashcard."""

    def __init__(self, question, answer):
        """
        Initializes a new flashcard.

        :param question: The question on the flashcard.
        :param answer: The correct answer to the question.
        """
        self.question = question
        self.answer = answer
        self.difficulty = 1.0


class Trainer:
    """Spaced repetition trainer algorithm implementation."""

    def __init__(self):
        """Initializes a new trainer."""
        self.cards = []

    def add_card(self, card):
        """
        Adds a new flashcard to the trainer.

        :param card: The flashcard to add.
        """
        self.cards.append(card)

    def review_card(self, card):
        """
        Reviews a single flashcard and updates its difficulty.

        :param card: The flashcard to review.
        """
        if card.difficulty < 1.0:
            card.difficulty *= 2
        else:
            card.difficulty = 1.0

    def schedule_review(self, card):
        """
        Schedules a review of the given flashcard at an optimal time.

        :param card: The flashcard to review.
        :return: A tuple containing the review date and interval.
        """
        # Simple exponential backoff algorithm
        interval = 1 << int(card.difficulty)
        return (int(interval * math.log(card.difficulty)), interval)


def main():
    # Example usage:
    tutor = Trainer()
    card = Flashcard("What is the brightest star in Orion?", "Betelgeuse")
    tutor.add_card(card)
    print(tutor.schedule_review(card))


if __name__ == "__main__":
    main()
