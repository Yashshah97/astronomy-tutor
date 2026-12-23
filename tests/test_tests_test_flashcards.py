import unittest
from unittest.mock import patch
from astronomy_tutor import tests_test_flashcards

class TestTestFlashcards(unittest.TestCase):
    @patch('unittest.main')
    def test_main(self, mock_main): 
        with self.assertRaises(SystemExit) as e:
            tests_test_flashcards()
        self.assertEqual(e.exception.code, 0)

if __name__ == "__main__":
    unittest.main()
