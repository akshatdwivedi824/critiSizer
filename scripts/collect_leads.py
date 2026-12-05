"""Store approved comment leads as source items, so the normal scoring run can
draft findings from them and the review queue decides. Nothing is published here.

Only links from the allowed outlets are stored (same rule as add_sources.py).

Run:
    uv run python scripts/collect_leads.py --dry-run
    uv run python scripts/collect_leads.py
"""
from __future__ import annotations

import argparse
import logging
from collections.abc import Callable

from add_sources import Page, add_sources, fetch_page
from sqlalchemy import select

from critisizer.db import SessionLocal
from critisizer.models import Policy, Rating

logger = logging.getLogger("collect_leads")


def collect_leads(
    session, *, dry_run: bool = False, fetch: Callable[[str], Page] = fetch_page
) -> dict[str, int]:
    leads = session.scalars(
        select(Rating).where(Rating.lead_status == "approved").order_by(Rating.id)
    ).all()
    totals = {"stored": 0, "skipped": 0}
    for rating in leads:
        policy = session.get(Policy, rating.policy_id)
        counts = add_sources(
            session, policy, [(rating.source_url, None)], dry_run=dry_run, fetch=fetch
        )
        if counts.get("stored"):
            totals["stored"] += 1
            if not dry_run:
                rating.lead_status = "collected"
        else:
            totals["skipped"] += 1
            reason = ", ".join(k for k in counts) or "unknown"
            logger.info("Lead %d not stored: %s", rating.id, reason)
    session.flush()
    return totals


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    with SessionLocal() as session:
        totals = collect_leads(session, dry_run=args.dry_run)
        if not args.dry_run:
            session.commit()
    logger.info("Leads stored: %(stored)d, skipped: %(skipped)d", totals)


if __name__ == "__main__":
    main()
