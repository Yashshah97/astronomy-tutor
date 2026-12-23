# Astronomy Flashcard Tutor

This project is an interactive tool designed to help astronomers learn and retain information about celestial bodies and their light patterns. The Astronomy Flashcard Tutor uses spaced repetition to optimize the learning process, ensuring that users are challenged at just the right moment to build long-term retention of key concepts. With its pure Python implementation and comprehensive documentation, this tutor is a valuable resource for anyone looking to improve their knowledge in astronomy.

## What makes it unique

Combines star catalogs and light curves with a spaced-repetition trainer with progress tracking — a niche where few ready-made tools exist.

## Features

- **`astronomy_tutor/flashcards.py`** — Flashcard model and logic
- **`astronomy_tutor/catalogs.py`** — Star catalog data models and retrieval
- **`astronomy_tutor/trainer.py`** — Spaced repetition trainer algorithm implementation
- **`astronomy_tutor/progress.py`** — Progress tracking model and storage
- **`astronomy_tutor/tests_test_flashcards.py`** — Flashcard model unit tests
- **`astronomy_tutor/core.py`** — main domain logic and public entry points

## Tech stack

- **Python 3** — pure standard library, **zero external dependencies**
- **unittest** for the test suite (6/6 module suites passing)
- Local-first: no network calls, no API keys, runs anywhere Python runs

## How to run

```bash
git clone https://github.com/Yashshah97/astronomy-tutor.git
cd astronomy-tutor

# run the demo
python3 examples/demo.py

# run the tests
python3 -m unittest discover -s tests -t .
```

No installation step is needed — there is nothing to `pip install`.

## Project structure

```
astronomy-tutor/
├── astronomy_tutor/
│   ├── flashcards.py
│   ├── catalogs.py
│   ├── trainer.py
│   ├── progress.py
│   ├── tests_test_flashcards.py
│   ├── core.py
├── tests/               # unittest suite (verified passing)
├── examples/demo.py     # runnable demo (verified)
├── docs/
└── README.md
```

See [docs/PLAN.md](docs/PLAN.md) for the architecture and
[docs/usage.md](docs/usage.md) for API notes.

## About

Domain: **astronomy** · Archetype: **tutor** ·
Built autonomously by JARVIS on 2026-12-23. MIT licensed.
