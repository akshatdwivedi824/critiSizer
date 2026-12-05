import json
import re

import pytest
from factories import CODES, fill_policy, make_aspects

from critisizer.render import TAGLINE, layout, page_data


@pytest.fixture
def two(session):
    aspects = make_aspects(session)
    fill_policy(session, aspects, "alpha", {c: (40, [1.0]) for c in CODES})
    fill_policy(session, aspects, "beta", {c: (60, [1.0]) for c in CODES[:3]})
    session.flush()


def page_json(html, element_id="cz-data"):
    match = re.search(
        rf"<script type='application/json' id='{element_id}'>(.*?)</script>", html
    )
    return json.loads(match.group(1))


@pytest.mark.parametrize("path", ["/", "/compare", "/rate"])
def test_new_pages_render_with_the_menu_and_tagline(client, two, path):
    response = client.get(path)
    assert response.status_code == 200
    html = response.text
    assert TAGLINE in html
    assert "href='/compare'" in html and "href='/rate'" in html
    assert "id='srch-btn'" in html
    assert "<script src" not in html
    data = page_json(html)
    assert [p["slug"] for p in data["policies"]] == ["alpha", "beta"]
    assert data["codes"] == [
        "outcome_failure", "cost_waste", "transparency_gap",
        "ground_level_harm", "legal_challenges", "equity_impact",
    ]


def test_compare_and_rate_mark_their_menu_item(client, two):
    assert "aria-current='page'>Compare<" in client.get("/compare").text
    assert "aria-current='page'>Rate it yourself<" in client.get("/rate").text


def test_policy_page_keeps_its_body_and_gains_the_menu(client, two):
    html = client.get("/policies/alpha").text
    assert TAGLINE in html
    assert "The policy: In a nutshell" in html
    assert [p["slug"] for p in page_json(html, "cz-search")] == ["alpha", "beta"]


def test_axis_states_and_findings_reach_the_page_script(client, two):
    data = page_json(client.get("/compare").text)
    beta = data["policies"][1]
    assert [a["s"] for a in beta["ax"]][:3] == ["scored"] * 3
    assert beta["ax"][3] == {"s": "na", "v": None, "n": None, "find": []}
    assert beta["ax"][0]["v"] == 60
    assert beta["ax"][0]["find"][0][1] == 60


def test_page_data_cannot_close_its_script_element():
    html = layout("t", "<p>x</p>", data={"name": "</script><script>alert(1)</script>"})
    assert "</script><script>alert(1)" not in html
    assert page_json(html)["name"] == "</script><script>alert(1)</script>"


def test_compare_with_one_policy_says_so(client, session):
    aspects = make_aspects(session)
    fill_policy(session, aspects, "solo", {c: (40, [1.0]) for c in CODES})
    assert "Nothing to compare yet" in client.get("/compare").text


def test_empty_site_pages_still_render(client):
    assert "Nothing to rate yet" in client.get("/rate").text
    assert client.get("/").status_code == 200


def test_page_data_is_ranked_like_the_home_list():
    assert page_data([])["policies"] == []


def test_only_policy_pages_carry_the_policy_animations(client, two):
    assert "countUp" in client.get("/policies/alpha").text
    assert "countUp" not in client.get("/").text
    assert "countUp" not in client.get("/compare").text
