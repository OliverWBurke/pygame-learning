"""Keeps the top score in a file, so it's still there next time."""

from loguru import logger
from platformdirs import user_data_path

TOP_SCORE_FILE = user_data_path("pygame-learning", appauthor=False) / "top_score.txt"


def load_top_score() -> int:
    try:
        return max(0, int(TOP_SCORE_FILE.read_text()))
    except FileNotFoundError:
        return 0
    except (OSError, ValueError) as error:
        logger.warning(f"Couldn't read the top score, starting from 0: {error}")
        return 0


def save_top_score(top_score: int) -> None:
    try:
        TOP_SCORE_FILE.parent.mkdir(parents=True, exist_ok=True)
        TOP_SCORE_FILE.write_text(str(top_score))
    except OSError as error:
        logger.warning(f"Couldn't save the top score: {error}")
