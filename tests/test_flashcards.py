import unittest
from datetime import timedelta, timezone
from astronomy_tutor import flashcards
import time

class TestFlashcard(unittest.TestCase):

    def test_create_flashcard(self):
        question = "What is the capital of France?"
        answer = "Paris"
        card = flashcards.create_flashcard(question, answer)
        self.assertEqual(card.question, question)
        self.assertEqual(card.answer, answer)

    def test_review(self):
        question = "What is the capital of France?"
        answer = "Paris"
        card = flashcards.create_flashcard(question, answer)
        original_due_date = card.due_date
        card.review()
        self.assertGreater(card.last_reviewed_at, time.time())
        self.assertEqual(int((time.time() - card.created_at) / 86400), 0)
        self.assertLessEqual(card.due_date, original_due_date)

if __name__ == '__main__':
    unittest.main()
