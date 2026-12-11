"""Score an AI use case: value, feasibility, risk tier, required controls and a decision.

Everything here is a plain rule a person can read and argue with. No model is involved:
a governance decision that cannot be explained is not much use to anyone.
"""

from __future__ import annotations

from dataclasses import dataclass, field

TIERS = ("low", "medium", "high", "stop")

ALLOWED = {
    "personal_data": ("none", "personal", "special_category"),
    "decision_role": ("none", "informs_human", "recommends", "decides"),
    "audience": ("internal", "client_facing_reviewed", "client_facing_direct"),
    "autonomy": ("suggests", "acts_with_approval", "acts_alone"),
    "data_location": ("tenant", "approved_vendor", "unapproved"),
}

# Controls are cumulative: a medium use case needs the low ones too, and so on.
CONTROLS = {
    "low": {
        "C01": "Named business owner",
        "C02": "Approved tool and approved data location",
        "C03": "Acceptable use policy read and accepted by every user",
        "C04": "User checks the output before using it",
        "C05": "Entry in the use-case register",
    },
    "medium": {
        "C06": "Data protection screening completed and filed",
        "C07": "Evaluation set with an agreed pass mark, run before launch and after any change",
        "C08": "Named human reviews output before it leaves the team or reaches a client",
        "C09": "Inputs, outputs and the reviewer are logged",
        "C10": "Quarterly review of quality, incidents and use",
        "C11": "Guidance and training for users",
    },
    "high": {
        "C12": "Full data protection impact assessment, signed off by the data protection officer",
        "C13": "Sign-off by compliance and the accountable senior manager",
        "C14": "Adversarial and edge-case testing, including bias testing where people are affected",
        "C15": "Live monitoring with thresholds and an off switch",
        "C16": "People are told when AI is involved and how to reach a human",
        "C17": "Incident and complaint route tested before launch",
        "C18": "Pilot with a small group first, with exit criteria",
    },
}


@dataclass
class Assessment:
    id: str
    name: str
    owner: str
    value: int
    feasibility: int
    tier: str
    reasons: list[str] = field(default_factory=list)
    controls: dict[str, str] = field(default_factory=dict)
    decision: str = ""
    decision_reason: str = ""


def _band(x: float, edges: tuple[float, ...]) -> int:
    return sum(1 for e in edges if x >= e)


def value_score(v: dict) -> int:
    """0 to 10: time saved (1-5) + reach (0-2) + quality or risk benefit (0-3)."""
    hours = 1 + _band(v["hours_saved_per_month"], (10, 40, 100, 250))
    reach = _band(v["people_affected"], (25, 100))
    return hours + reach + int(v["quality_benefit"])


def feasibility_score(f: dict) -> int:
    """3 to 9: data readiness + technical simplicity + ease of change, each 1 to 3."""
    return int(f["data_ready"]) + int(f["simplicity"]) + int(f["ease_of_change"])


def risk_triggers(r: dict) -> list[tuple[str, str]]:
    """Every rule that fires, as (tier, reason). The tier of the use case is the highest."""
    out: list[tuple[str, str]] = []
    personal = r["personal_data"] != "none"
    client_facing = r["audience"] != "internal"

    if r["data_location"] == "unapproved":
        out.append(("stop", "Data would leave approved systems"))
    if r["decision_role"] == "decides":
        out.append(("stop", "Makes a significant decision about a person with no human involved"))

    if r["personal_data"] == "special_category":
        out.append(("high", "Uses special category data"))
    if r["decision_role"] == "recommends":
        out.append(("high", "Ranks or recommends an outcome for a person"))
    if r["audience"] == "client_facing_direct":
        out.append(("high", "Output reaches clients with no human review"))
    if r["autonomy"] == "acts_alone":
        out.append(("high", "Takes actions in other systems without approval"))
    if r["regulated_activity"] and r["decision_role"] == "informs_human":
        out.append(("high", "Feeds a regulated decision about a person"))

    if personal:
        out.append(("medium", "Uses personal data"))
    if r["audience"] == "client_facing_reviewed":
        out.append(("medium", "Output reaches clients after human review"))
    if r["decision_role"] == "informs_human" and not r["regulated_activity"]:
        out.append(("medium", "Informs a decision about a person"))
    if r["regulated_activity"]:
        out.append(("medium", "Supports a regulated activity"))
    if r["autonomy"] == "acts_with_approval":
        out.append(("medium", "Takes actions in other systems after approval"))
    if r["data_location"] == "approved_vendor" and (personal or client_facing):
        out.append(("medium", "Personal or client data is processed by a vendor"))
    return out


def tier_of(triggers: list[tuple[str, str]]) -> str:
    return max((t for t, _ in triggers), key=TIERS.index, default="low")


def controls_for(tier: str) -> dict[str, str]:
    if tier == "stop":
        return {}
    out: dict[str, str] = {}
    for level in TIERS[: TIERS.index(tier) + 1]:
        out.update(CONTROLS[level])
    return out


def decide(value: int, feasibility: int, tier: str) -> tuple[str, str]:
    if tier == "stop":
        return "Do not proceed as designed", "Redesign so a rule in the stop list no longer applies"
    if value >= 6 and feasibility >= 6:
        if tier == "high":
            return "Pilot with full controls", "High value and buildable, but high risk"
        return "Do now", "High value, buildable, and the risk is manageable with standard controls"
    if value >= 6:
        return "Prepare", "High value, but not ready to build: fix data, complexity or change first"
    if tier == "low" and feasibility >= 7:
        return "Quick win", "Modest value, low risk and easy: let the team run it"
    return "Backlog", "Value does not yet justify the effort and controls"


def validate(uc: dict) -> None:
    for key in ("id", "name", "owner", "value", "feasibility", "risk"):
        if key not in uc:
            raise ValueError(f"{uc.get('id', '?')}: missing '{key}'")
    for key, allowed in ALLOWED.items():
        got = uc["risk"].get(key)
        if got not in allowed:
            raise ValueError(f"{uc['id']}: risk.{key} is {got!r}, expected one of {allowed}")
    if not isinstance(uc["risk"].get("regulated_activity"), bool):
        raise ValueError(f"{uc['id']}: risk.regulated_activity must be true or false")
    for key in ("data_ready", "simplicity", "ease_of_change"):
        if uc["feasibility"].get(key) not in (1, 2, 3):
            raise ValueError(f"{uc['id']}: feasibility.{key} must be 1, 2 or 3")
    if uc["value"].get("quality_benefit") not in (0, 1, 2, 3):
        raise ValueError(f"{uc['id']}: value.quality_benefit must be 0 to 3")


def assess(uc: dict) -> Assessment:
    validate(uc)
    value = value_score(uc["value"])
    feas = feasibility_score(uc["feasibility"])
    triggers = risk_triggers(uc["risk"])
    tier = tier_of(triggers)
    decision, why = decide(value, feas, tier)
    return Assessment(
        id=uc["id"],
        name=uc["name"],
        owner=uc["owner"],
        value=value,
        feasibility=feas,
        tier=tier,
        reasons=[reason for t, reason in triggers if t == tier] or ["No risk rule applies"],
        controls=controls_for(tier),
        decision=decision,
        decision_reason=why,
    )
