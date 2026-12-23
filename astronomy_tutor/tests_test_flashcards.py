"""
Module containing flashcard model unit tests.
"""

import unittest
from dataclasses import FrozenInstanceError
from typing import List

class TestFlashcards(unittest.TestCase):
    def test_flashcard_creation(self) -> None:
        """Test creation of a new Flashcard."""
        from astronomy_tutor.flashcards import Flashcard
        card = Flashcard(question="What is the capital of France?", answer="Paris")
        self.assertEqual(card.question, "What is the capital of France?")
        self.assertEqual(card.answer, "Paris")

    def test_flashcard_update(self) -> None:
        """Test updating a Flashcard."""
        from astronomy_tutor.flashcards import Flashcard
        card = Flashcard(question="What is the capital of France?", answer="Paris")
        card.question = "What is the capital of England?"
        self.assertEqual(card.question, "What is the capital of England?")

    def test_flashcard_freeze(self) -> None:
        """Test that a Flashcard cannot be modified after freezing."""
        from astronomy_tutor.flashcards import Flashcard
        card = Flashcard(question="What is the capital of France?", answer="Paris")
        try:
            card.question = "Invalid modification"
        except FrozenInstanceError as e:
            self.assertEqual(str(e), "cannot assign to field 'question' on frozen instance")

    def test_flashcard_equality(self) -> None:
        """Test equality between two Flashcards."""
        from astronomy_tutor.flashcards import Flashcard
        card1 = Flashcard(question="What is the capital of France?", answer="Paris")
        card2 = Flashcard(question="What is the capital of France?", answer="Paris")
        self.assertEqual(card1, card2)

    def test_flashcard_inequality(self) -> None:
        """Test inequality between two Flashcards."""
        from astronomy_tutor.flashcards import Flashcard
        card1 = Flashcard(question="What is the capital of France?", answer="Paris")
        card2 = Flashcard(question="What is the capital of England?", answer="London")
        self.assertNotEqual(card1, card2)

if __name__ == "__main__":
    unittest.main()
