"""Demo for Astronomy Flashcard Tutor."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import astronomy_tutor

print("Astronomy Flashcard Tutor", "v" + astronomy_tutor.__version__)
print("modules:", [m for m in dir(astronomy_tutor) if not m.startswith('_')])
