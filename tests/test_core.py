import unittest
from astronomy_tutor import core

class TestCore(unittest.TestCase):

    def test_flashcard_init(self):
        card = core.Flashcard("Test question", "Test answer")
        self.assertEqual(card.question, "Test question")
        self.assertEqual(card.answer, "Test answer")

    def test_flashcard_due(self):
        now = int(time.time())
        past_review = now - 1000
        card = core.Flashcard("", "")
        card.last_reviewed = past_review
        self.assertEqual(card.due, 1000)

    def test_tutor_add_flashcard(self):
        tutor = core.Tutor()
        card = tutor.add_flashcard("Test question", "Test answer")
        self.assertIn(card, tutor.flashcards)

    def test_tutor_review_flashcard(self):
        tutor = core.Tutor()
        card = tutor.add_flashcard("Test question", "Test answer")
        reviewed_card = tutor.review_flashcard(0)
        self.assertEqual(reviewed_card.last_reviewed, int(time.time()))
        self.assertIn(tutor.progress[0], [0, 1])

if __name__ == "__main__":
    unittest.main()
