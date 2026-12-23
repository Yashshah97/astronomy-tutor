"""
Progress tracking model and storage.

This module provides a simple progress tracking system for the Astronomy Flashcard Tutor.
It stores the number of days since each card was last reviewed in a dictionary,
where keys are card IDs and values are the number of days since review.
"""

class Progress:
    def __init__(self):
        """
        Initialize an empty progress tracker.

        :return: An instance of Progress
        """
        self.progress = {}

    def add_card(self, card_id):
        """
        Add a new card to the progress tracker.

        :param card_id: The ID of the card to add
        """
        self.progress[card_id] = 0

    def update_card(self, card_id, days_since_review):
        """
        Update the number of days since a card was last reviewed.

        :param card_id: The ID of the card to update
        :param days_since_review: The new number of days since review
        """
        self.progress[card_id] = days_since_review

    def get_days_since_review(self, card_id):
        """
        Get the number of days since a card was last reviewed.

        :param card_id: The ID of the card to check
        :return: The number of days since review, or 0 if unknown
        """
        return self.progress.get(card_id, 0)

    def get_all_cards(self):
        """
        Get all cards in the progress tracker.

        :return: A dictionary mapping card IDs to their last review date
        """
        return self.progress.copy()

def load_progress(filename='progress.json'):
    """
    Load progress from a file.

    :param filename: The name of the file to load (default: 'progress.json')
    :return: An instance of Progress with loaded data
    """
    import json

    try:
        with open(filename, 'r') as f:
            progress = json.load(f)
        return Progress(progress)
    except FileNotFoundError:
        return Progress()

def save_progress(progress, filename='progress.json'):
    """
    Save progress to a file.

    :param progress: The progress tracker to save
    :param filename: The name of the file to save (default: 'progress.json')
    """
    import json

    with open(filename, 'w') as f:
        json.dump(progress.progress, f)
