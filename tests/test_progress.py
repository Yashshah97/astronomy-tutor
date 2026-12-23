import unittest
from astronomy_tutor import progress

class TestProgress(unittest.TestCase):
    def test_init(self):
        p = progress.Progress()
        self.assertEqual(p.progress, {})

    def test_add_card(self):
        p = progress.Progress()
        p.add_card('card1')
        self.assertIn('card1', p.progress)
        self.assertEqual(p.get_days_since_review('card1'), 0)

    def test_update_card(self):
        p = progress.Progress()
        p.update_card('card1', 10)
        self.assertEqual(p.get_days_since_review('card1'), 10)

    def test_get_all_cards(self):
        p = progress.Progress()
        p.add_card('card1')
        p.add_card('card2')
        self.assertEqual(len(p.get_all_cards()), 2)

    def test_load_progress(self):
        with open('progress.json', 'w') as f:
            json.dump({'card1': 10, 'card2': 20}, f)
        p = progress.load_progress()
        self.assertEqual(p.progress, {'card1': 10, 'card2': 20})

    def test_save_progress(self):
        p = progress.Progress()
        p.add_card('card1')
        p.save_progress()

if __name__ == '__main__':
    unittest.main()
