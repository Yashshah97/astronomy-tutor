import unittest
from astronomy_tutor import trainer


class TestTrainer(unittest.TestCase):

    def test_flashcard_init(self):
        card = trainer.Flashcard("What is the brightest star in Orion?", "Betelgeuse")
        self.assertEqual(card.question, "What is the brightest star in Orion?")
        self.assertEqual(card.answer, "Betelgeuse")

    def test_trainer_add_card(self):
        tutor = trainer.Trainer()
        card = trainer.Flashcard("What is the brightest star in Orion?", "Betelgeuse")
        tutor.add_card(card)
        self.assertIn(card, tutor.cards)

    def test_review_card(self):
        card = trainer.Flashcard("What is the brightest star in Orion?", "Betelgeuse")
        tutor = trainer.Trainer()
        tutor.add_card(card)
        tutor.review_card(card)
        self.assertEqual(card.difficulty, 2.0)

    def test_schedule_review(self):
        card = trainer.Flashcard("What is the brightest star in Orion?", "Betelgeuse")
        tutor = trainer.Trainer()
        tutor.add_card(card)
        review_date, interval = tutor.schedule_review(card)
        self.assertGreaterEqual(review_date, 1)


if __name__ == "__main__":
    unittest.main()
