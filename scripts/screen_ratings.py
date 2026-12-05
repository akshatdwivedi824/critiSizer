"""Pre-screen pending ratings (weekly). Advice only: a person still decides.

Each pending, unscreened rating gets flags (straight-lining, extremes only, far
from the accepted average, a burst of new accounts, spammy comment), a note, and,
when a model is available, an extracted claim. A comment with a claim and a
source link becomes a lead candidate for /api/admin/leads.

Run:
    uv run python scripts/screen_ratings.py            # uses Gemini if a key is set
    uv run python scripts/screen_ratings.py --no-model # rule checks only
"""
from __future__ import annotations

import argparse
import logging
import os

from critisizer.db import SessionLocal
from critisizer.rating_screen import model_extractor, screen_pending
from critisizer.scorecard import load_active_rubric

logger = logging.getLogger("screen_ratings")


def build_extractor():
    from critisizer.scoring.gemini import (
        CALL_LEDGER,
        DEFAULT_DAILY_CAP,
        CallLedger,
        GeminiScorer,
        load_api_key,
    )

    key = load_api_key()
    if not key:
        logger.warning("No Gemini key: comments are checked by rules only.")
        return None
    # Shares the scoring run's daily call ledger and cap (free tier).
    cap = int(os.environ.get("CRITISIZER_GEMINI_DAILY_CAP", DEFAULT_DAILY_CAP))
    return model_extractor(GeminiScorer(key, CallLedger(CALL_LEDGER, cap)).generate_json)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-model", action="store_true")
    parser.add_argument("--limit", type=int, default=200)
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    extractor = None if args.no_model else build_extractor()
    with SessionLocal() as session:
        rubric = load_active_rubric(session)
        count = screen_pending(
            session,
            extractor=extractor,
            min_ratings=rubric.min_ratings,
            limit=args.limit,
        )
        session.commit()
    logger.info("Screened %d pending rating(s).", count)


if __name__ == "__main__":
    main()
