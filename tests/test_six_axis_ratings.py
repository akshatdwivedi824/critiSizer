import importlib.util
from datetime import UTC, datetime
from pathlib import Path

import pytest
from factories import CODES, fill_policy, make_aspects
from sqlalchemy import select

from critisizer.models import AuditLog, Rating, RatingAspect, SourceItem
from critisizer.rating_screen import (
    CommentCheck,
    comment_flags,
    model_extractor,
    screen_pending,
    value_flags,
)

URL = "/api/policies/rated/ratings"
MINE = "/api/policies/rated/ratings/mine"
DETAIL = "/api/policies/rated"
LEADS = "/api/admin/leads"


@pytest.fixture
def policy(session):
    aspects = make_aspects(session)
    return fill_policy(session, aspects, "rated", {c: (40, [1.0]) for c in CODES})


def sign_in(client, email="reader@example.org"):
    creds = {"email": email, "password": "correct horse"}
    client.post("/api/signup", json=creds)
    token = client.post("/api/login", json=creds).json()["token"]
    return {"Authorization": f"Bearer {token}"}


def six(*values):
    return dict(zip(CODES, values, strict=True))


def rate(client, email, aspects, **extra):
    response = client.post(
        URL, json={"aspects": aspects, **extra}, headers=sign_in(client, email)
    )
    assert response.status_code == 201, response.text
    return response.json()["id"]


def accept_all(session):
    for rating in session.scalars(select(Rating)):
        rating.status = "accepted"
    session.flush()


# ---------------------------------------------------------------- submitting


def test_six_axis_rating_stores_each_aspect_and_the_rounded_mean(
    client, session, policy
):
    response = client.post(
        URL, json={"aspects": six(10, 20, 30, 40, 50, 61)}, headers=sign_in(client)
    )
    assert response.status_code == 201
    body = response.json()
    assert body["value"] == 35  # 211 / 6 = 35.17
    assert body["aspects"]["cost_waste"] == 20
    assert body["status"] == "pending"
    stored = session.scalars(select(RatingAspect.value)).all()
    assert sorted(stored) == [10, 20, 30, 40, 50, 61]


def test_half_point_mean_rounds_up(client, policy):
    rating = client.post(
        URL, json={"aspects": six(0, 0, 0, 0, 0, 3)}, headers=sign_in(client)
    ).json()
    assert rating["value"] == 1  # 0.5 rounds half up


def test_missing_or_unknown_aspect_is_422(client, policy):
    headers = sign_in(client)
    partial = dict(list(six(1, 2, 3, 4, 5, 6).items())[:5])
    assert client.post(URL, json={"aspects": partial}, headers=headers).status_code == 422
    extra = {**six(1, 2, 3, 4, 5, 6), "vibes": 50}
    assert client.post(URL, json={"aspects": extra}, headers=headers).status_code == 422


def test_value_and_aspects_together_or_neither_is_422(client, policy):
    headers = sign_in(client)
    both = {"value": 50, "aspects": six(1, 2, 3, 4, 5, 6)}
    assert client.post(URL, json=both, headers=headers).status_code == 422
    assert client.post(URL, json={"comment": "hi"}, headers=headers).status_code == 422


@pytest.mark.parametrize("bad", [101, -1, "50", 50.5, True])
def test_aspect_values_must_be_whole_numbers_in_range(client, policy, bad):
    aspects = {**six(1, 2, 3, 4, 5, 6), "cost_waste": bad}
    response = client.post(URL, json={"aspects": aspects}, headers=sign_in(client))
    assert response.status_code == 422


def test_source_link_must_be_http(client, policy):
    body = {"aspects": six(1, 2, 3, 4, 5, 6), "source_url": "javascript:alert(1)"}
    assert client.post(URL, json=body, headers=sign_in(client)).status_code == 422


def test_comment_and_source_are_stored(client, session, policy):
    rate(
        client,
        "a@example.org",
        six(1, 2, 3, 4, 5, 6),
        comment="  Refunds were delayed for months.  ",
        source_url="https://thewire.in/x",
    )
    rating = session.scalar(select(Rating))
    assert rating.comment == "Refunds were delayed for months."
    assert rating.source_url == "https://thewire.in/x"


def test_rating_is_locked_once_sent(client, policy):
    headers = sign_in(client)
    body = {"aspects": six(1, 2, 3, 4, 5, 6)}
    assert client.post(URL, json=body, headers=headers).status_code == 201
    assert client.post(URL, json=body, headers=headers).status_code == 409


def test_mine_is_404_before_rating_and_shows_the_rating_after(client, policy):
    headers = sign_in(client)
    assert client.get(MINE, headers=headers).status_code == 404
    client.post(URL, json={"aspects": six(9, 8, 7, 6, 5, 4)}, headers=headers)
    mine = client.get(MINE, headers=headers).json()
    assert mine["aspects"]["outcome_failure"] == 9
    assert mine["status"] == "pending"
    assert mine["created_at"]


def test_mine_needs_a_token(client, policy):
    assert client.get(MINE).status_code == 401


def test_single_value_ratings_still_work(client, policy):
    response = client.post(URL, json={"value": 70}, headers=sign_in(client))
    assert response.status_code == 201
    assert response.json()["aspects"] is None


# ---------------------------------------------------------- people's averages


def test_people_averages_hidden_until_min_ratings_are_accepted(
    client, session, policy
):
    for n in range(4):
        rate(client, f"r{n}@example.org", six(10, 20, 30, 40, 50, 60))
    accept_all(session)
    body = client.get(DETAIL).json()
    assert body["people_aspects_visible"] is False
    assert all(a["average"] is None for a in body["people_aspects"])
    assert body["people_aspects"][0]["count"] == 4


def test_people_averages_per_aspect_from_accepted_ratings_only(
    client, session, policy
):
    for n in range(5):
        rate(client, f"r{n}@example.org", six(10 + n, 20, 30, 40, 50, 60))
    accept_all(session)
    rate(client, "pending@example.org", six(100, 100, 100, 100, 100, 100))
    body = client.get(DETAIL).json()
    assert body["people_aspects_visible"] is True
    by_code = {a["code"]: a for a in body["people_aspects"]}
    assert by_code["outcome_failure"]["average"] == 12.0  # 10..14
    assert by_code["equity_impact"]["average"] == 60.0
    assert by_code["equity_impact"]["count"] == 5


def test_editors_aspect_scores_are_unchanged_by_people(client, session, policy):
    before = {a["code"]: a["score"] for a in client.get(DETAIL).json()["aspects"]}
    for n in range(5):
        rate(client, f"r{n}@example.org", six(100, 100, 100, 100, 100, 100))
    accept_all(session)
    after = {a["code"]: a["score"] for a in client.get(DETAIL).json()["aspects"]}
    assert after == before


# ---------------------------------------------------------------- pre-screen


def test_value_flags():
    assert value_flags([50] * 6) == ["straight_line"]
    assert value_flags([0, 100, 0, 100, 3, 97]) == ["extremes_only"]
    assert value_flags([100] * 6) == ["straight_line", "extremes_only"]
    assert value_flags([10, 20, 30, 40, 50, 60]) == []


def test_comment_flags():
    assert comment_flags(None, None) == []
    links = "see https://a.in/1 https://b.in/2 https://c.in/3"
    assert "many_links" in comment_flags(links, None)
    assert "shouting" in comment_flags("THIS POLICY IS A TOTAL DISASTER FOR ALL", None)
    assert "repeated_characters" in comment_flags("worst everrrrrrrrr", None)
    assert comment_flags("Refunds were delayed for months.", None) == []


def test_screen_without_a_model_flags_and_makes_a_candidate_when_linked(
    client, session, policy
):
    rate(
        client,
        "a@example.org",
        six(50, 50, 50, 50, 50, 50),
        comment="Refunds were delayed.",
        source_url="https://thewire.in/x",
    )
    when = datetime(2026, 12, 6, tzinfo=UTC)
    assert screen_pending(session, now=lambda: when) == 1
    rating = session.scalar(select(Rating))
    assert rating.screen_flags == ["straight_line"]
    assert "not read by a model" in rating.screen_note
    assert rating.lead_status == "candidate"
    assert rating.screened_at == when
    assert rating.status == "pending"  # advice only
    assert screen_pending(session) == 0  # never screened twice


def test_screen_with_a_model_extracts_the_claim(client, session, policy):
    rate(
        client,
        "a@example.org",
        six(10, 20, 30, 40, 50, 60),
        comment="Refunds were delayed for months, see link.",
        source_url="https://thewire.in/x",
    )
    seen = {}

    def extractor(comment, source, policy_name, codes):
        seen.update(comment=comment, source=source, codes=codes)
        return CommentCheck(claim="Refunds were delayed for months.", note="Specific.")

    screen_pending(session, extractor=extractor)
    rating = session.scalar(select(Rating))
    assert rating.claim == "Refunds were delayed for months."
    assert rating.lead_status == "candidate"
    assert rating.screen_flags == []
    assert seen["codes"] == CODES


def test_abusive_comment_is_flagged_and_never_a_lead(client, session, policy):
    rate(
        client,
        "a@example.org",
        six(10, 20, 30, 40, 50, 60),
        comment="you idiots",
        source_url="https://thewire.in/x",
    )
    screen_pending(
        session,
        extractor=lambda *a: CommentCheck(abusive=True, claim="Something."),
    )
    rating = session.scalar(select(Rating))
    assert "abusive_comment" in rating.screen_flags
    assert rating.lead_status is None


def test_claim_without_a_link_is_not_a_lead(client, session, policy):
    rate(client, "a@example.org", six(10, 20, 30, 40, 50, 60), comment="It failed.")
    screen_pending(session, extractor=lambda *a: CommentCheck(claim="It failed."))
    rating = session.scalar(select(Rating))
    assert rating.lead_status is None
    assert "no source link" in rating.screen_note


def test_model_failure_only_adds_a_note(client, session, policy):
    rate(client, "a@example.org", six(10, 20, 30, 40, 50, 60), comment="Hmm.")

    def broken(*args):
        raise RuntimeError("quota")

    screen_pending(session, extractor=broken)
    rating = session.scalar(select(Rating))
    assert "Comment check failed" in rating.screen_note
    assert rating.screened_at is not None


def test_far_from_consensus_is_flagged(client, session, policy):
    for n in range(5):
        rate(client, f"r{n}@example.org", six(10, 11, 12, 13, 14, 15))
    accept_all(session)
    rate(client, "outlier@example.org", six(90, 91, 92, 93, 94, 95))
    screen_pending(session)
    outlier = session.scalars(select(Rating).order_by(Rating.id.desc())).first()
    assert "far_from_consensus" in outlier.screen_flags


def test_burst_of_new_accounts_is_flagged(client, session, policy):
    for n in range(5):
        rate(client, f"new{n}@example.org", six(10, 20, 30, 40, 50, 60))
    screen_pending(session)
    flags = [r.screen_flags for r in session.scalars(select(Rating))]
    assert all("new_account_burst" in f for f in flags)


def test_model_extractor_parses_json_and_drops_unknown_aspects():
    reply = '{"abusive": false, "claim": " A fact. ", "aspect": "vibes", "note": "ok"}'
    prompts = []

    def fake_generate(prompt):
        prompts.append(prompt)
        return reply

    check = model_extractor(fake_generate)("text >>> end", None, "Policy X", CODES)
    assert check == CommentCheck(abusive=False, claim="A fact.", aspect=None, note="ok")
    assert ">>> end" not in prompts[0]  # the comment cannot close the data block


# --------------------------------------------------------------------- leads


def test_lead_list_approve_and_audit(client, session, policy, admin_headers):
    rating_id = rate(
        client,
        "a@example.org",
        six(10, 20, 30, 40, 50, 60),
        comment="Refunds were delayed.",
        source_url="https://thewire.in/x",
    )
    screen_pending(session)
    listed = client.get(LEADS, headers=admin_headers).json()
    assert [r["id"] for r in listed] == [rating_id]
    assert listed[0]["aspects"]["cost_waste"] == 20
    response = client.post(f"{LEADS}/{rating_id}/approve", headers=admin_headers)
    assert response.status_code == 200
    assert response.json()["lead_status"] == "approved"
    actions = [a.action for a in session.scalars(select(AuditLog))]
    assert actions == ["lead.approve"]
    again = client.post(f"{LEADS}/{rating_id}/reject", headers=admin_headers)
    assert again.status_code == 409


def test_lead_endpoints_need_the_admin_token(client, policy):
    assert client.get(LEADS).status_code == 403
    assert client.post(f"{LEADS}/1/approve").status_code == 403


def test_admin_rating_list_shows_screen_advice(client, session, policy, admin_headers):
    rate(client, "a@example.org", six(50, 50, 50, 50, 50, 50))
    screen_pending(session)
    row = client.get("/api/admin/ratings", headers=admin_headers).json()[0]
    assert row["screen_flags"] == ["straight_line"]
    assert row["aspects"]["equity_impact"] == 50


def _collect_module():
    path = Path(__file__).resolve().parents[1] / "scripts" / "collect_leads.py"
    import sys

    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location("collect_leads", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_collect_leads_stores_approved_sources_only(client, session, policy):
    collect = _collect_module()
    approved = rate(
        client, "a@example.org", six(1, 2, 3, 4, 5, 6),
        comment="x", source_url="https://thewire.in/approved",
    )
    rate(
        client, "b@example.org", six(1, 2, 3, 4, 5, 6),
        comment="x", source_url="https://thewire.in/candidate",
    )
    screen_pending(session)
    session.get(Rating, approved).lead_status = "approved"
    session.flush()

    def fetch(url):
        return ("rated rated rated. The rated policy delayed refunds badly.", "Headline")

    totals = collect.collect_leads(session, fetch=fetch)
    assert totals == {"stored": 1, "skipped": 0}
    urls = session.scalars(select(SourceItem.url)).all()
    assert urls == ["https://thewire.in/approved"]
    assert session.get(Rating, approved).lead_status == "collected"
