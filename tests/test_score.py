"""Each rule on its own, then the worked register as a whole."""

import copy
import re
from pathlib import Path

import pytest

from governance.build import chart_svg, load, load_risks
from governance.score import (
    CONTROLS,
    assess,
    controls_for,
    decide,
    feasibility_score,
    risk_triggers,
    tier_of,
    value_score,
)

ROOT = Path(__file__).parent.parent

SAFE = {
    "personal_data": "none",
    "decision_role": "none",
    "audience": "internal",
    "regulated_activity": False,
    "autonomy": "suggests",
    "data_location": "tenant",
}


def tier(**change) -> str:
    return tier_of(risk_triggers({**SAFE, **change}))


def test_nothing_risky_is_low():
    assert tier() == "low"


@pytest.mark.parametrize(
    "change, expected",
    [
        ({"personal_data": "personal"}, "medium"),
        ({"audience": "client_facing_reviewed"}, "medium"),
        ({"decision_role": "informs_human"}, "medium"),
        ({"regulated_activity": True}, "medium"),
        ({"autonomy": "acts_with_approval"}, "medium"),
        ({"personal_data": "special_category"}, "high"),
        ({"decision_role": "recommends"}, "high"),
        ({"audience": "client_facing_direct"}, "high"),
        ({"autonomy": "acts_alone"}, "high"),
        ({"decision_role": "informs_human", "regulated_activity": True}, "high"),
        ({"decision_role": "decides"}, "stop"),
        ({"data_location": "unapproved"}, "stop"),
    ],
)
def test_each_risk_rule(change, expected):
    assert tier(**change) == expected


def test_vendor_only_matters_when_the_data_is_personal_or_client_facing():
    assert tier(data_location="approved_vendor") == "low"
    assert tier(data_location="approved_vendor", personal_data="personal") == "medium"


def test_highest_rule_wins_and_value_cannot_buy_it_down():
    assert tier(personal_data="personal", audience="client_facing_direct") == "high"
    assert tier(personal_data="special_category", decision_role="decides") == "stop"
    assert decide(10, 9, "stop")[0] == "Do not proceed as designed"


@pytest.mark.parametrize(
    "hours, people, benefit, expected",
    [(9, 1, 0, 1), (10, 24, 0, 2), (99, 25, 1, 5), (100, 99, 2, 7), (250, 100, 3, 10)],
)
def test_value_bands_at_their_edges(hours, people, benefit, expected):
    got = value_score(
        {"hours_saved_per_month": hours, "people_affected": people, "quality_benefit": benefit}
    )
    assert got == expected


def test_feasibility_is_the_sum():
    assert feasibility_score({"data_ready": 1, "simplicity": 2, "ease_of_change": 3}) == 6


@pytest.mark.parametrize(
    "value, feas, tier_, expected",
    [
        (6, 6, "low", "Do now"),
        (6, 6, "medium", "Do now"),
        (6, 6, "high", "Pilot with full controls"),
        (6, 5, "medium", "Prepare"),
        (5, 7, "low", "Quick win"),
        (5, 7, "medium", "Backlog"),
        (5, 6, "low", "Backlog"),
    ],
)
def test_decision_thresholds(value, feas, tier_, expected):
    assert decide(value, feas, tier_)[0] == expected


def test_controls_are_cumulative():
    assert len(controls_for("low")) == 5
    assert len(controls_for("medium")) == 11
    assert len(controls_for("high")) == 18
    assert set(controls_for("low")) < set(controls_for("medium")) < set(controls_for("high"))
    assert controls_for("stop") == {}


def test_bad_input_is_rejected_with_the_use_case_named():
    ucs, _ = load()
    bad = copy.deepcopy(ucs[0])
    bad["risk"]["audience"] = "everyone"
    with pytest.raises(ValueError, match="UC-01: risk.audience"):
        assess(bad)
    bad = copy.deepcopy(ucs[0])
    bad["risk"]["regulated_activity"] = "no"
    with pytest.raises(ValueError, match="regulated_activity"):
        assess(bad)


# ---- the worked example ----------------------------------------------------------------


def test_worked_register_decisions():
    _, items = load()
    got = {a.id: (a.tier, a.decision) for a in items}
    assert got == {
        "UC-01": ("low", "Do now"),
        "UC-02": ("medium", "Do now"),
        "UC-03": ("medium", "Do now"),
        "UC-04": ("medium", "Do now"),
        "UC-05": ("high", "Pilot with full controls"),
        "UC-06": ("high", "Prepare"),
        "UC-07": ("stop", "Do not proceed as designed"),
        "UC-08": ("high", "Backlog"),
        "UC-09": ("low", "Quick win"),
    }


def test_same_idea_with_a_human_deciding_is_allowed():
    """UC-07 is stopped; UC-05 is the same process with an analyst making the decision."""
    ucs, _ = load()
    stopped = next(u for u in ucs if u["id"] == "UC-07")
    redesigned = copy.deepcopy(stopped)
    redesigned["risk"].update(decision_role="informs_human", autonomy="suggests")
    assert assess(stopped).tier == "stop"
    assert assess(redesigned).tier == "high"


def test_risk_register_is_consistent_with_the_assessments():
    _, items = load()
    by_id = {a.id: a for a in items}
    risks = load_risks()
    assert len({r["risk_id"] for r in risks}) == len(risks)
    for r in risks:
        a = by_id[r["use_case"]]
        assert r["owner"] == a.owner, r["risk_id"]
        assert r["residual"] <= r["inherent"], r["risk_id"]
        # a risk can only lean on controls its use case is actually required to have
        assert set(r["controls"]) <= set(a.controls), r["risk_id"]
    # every medium or high use case that is going ahead has at least one risk recorded
    covered = {r["use_case"] for r in risks}
    for a in items:
        if a.tier in ("medium", "high"):
            assert a.id in covered, a.id


def test_docs_list_every_control_and_every_rule():
    controls_doc = (ROOT / "framework" / "03-risk-tiers-and-controls.md").read_text()
    for level in CONTROLS.values():
        for cid, text in level.items():
            assert f"| {cid} | {text} |" in controls_doc, cid
    scoring_doc = (ROOT / "framework" / "02-scoring-model.md").read_text()
    assert len(re.findall(r"^\| \*\*(Stop|High|Medium)\*\* \|", scoring_doc, re.M)) == 13


def test_chart_has_a_mark_and_a_label_for_every_use_case():
    _, items = load()
    svg = chart_svg(items)
    for a in items:
        assert f">{a.id}</text>" in svg
    assert (
        svg.count("<circle")
        + svg.count('<rect x="')
        + svg.count("<polygon")
        + svg.count("<g stroke=")
        == len(items) + 4
    )  # nine marks plus four legend entries
