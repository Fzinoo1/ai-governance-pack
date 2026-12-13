"""The documents agree with the code and the register: ids exist, the DPIA matches UC-05."""

import re
from pathlib import Path

import pytest

from governance.build import load, load_risks
from governance.score import CONTROLS

ROOT = Path(__file__).parent.parent
FRAMEWORK = ROOT / "framework"
DPIA = ROOT / "register" / "dpia-uc05-onboarding-document-checks.md"
SUPPLIERS = FRAMEWORK / "08-supplier-assurance.md"
MONITORING = FRAMEWORK / "09-monitoring-fairness-and-drift.md"
NEW_DOCS = [DPIA, SUPPLIERS, MONITORING]

ALL_DOCS = sorted([ROOT / "README.md", *FRAMEWORK.glob("*.md"), *(ROOT / "register").glob("*.md")])

CONTROL_IDS = {cid for level in CONTROLS.values() for cid in level}
RISK_IDS = {r["risk_id"] for r in load_risks()}
USE_CASE_IDS = {a.id for a in load()[1]}

# How the DPIA reads the register's 1 to 5 scales into the ICO's words (its step 5).
LIKELIHOOD = {1: "Remote", 2: "Remote", 3: "Possible", 4: "Probable", 5: "Probable"}
SEVERITY = {1: "Minimal", 2: "Minimal", 3: "Significant", 4: "Severe", 5: "Severe"}


def overall(score: int) -> str:
    return "Low" if score <= 6 else "Medium" if score <= 12 else "High"


def section(text: str, heading: str) -> str:
    """The body of a '## ' section, up to the next one."""
    start = text.index(f"\n## {heading}")
    end = text.find("\n## ", start + 1)
    return text[start : end if end != -1 else None]


def table_rows(text: str) -> list[list[str]]:
    """Body rows of every markdown table in text, as lists of cells."""
    rows = []
    for line in text.splitlines():
        if line.startswith("|") and not line.startswith("|---"):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows


def ids_in(text: str) -> dict[str, set[str]]:
    return {
        "control": set(re.findall(r"\bC\d{2}\b", text)),
        "risk": set(re.findall(r"\bR\d{2}\b", text)),
        "use case": set(re.findall(r"\bUC-\d{2}\b", text)),
    }


# ---- every document -------------------------------------------------------------------


@pytest.mark.parametrize("doc", ALL_DOCS, ids=lambda p: p.name)
def test_every_id_a_document_mentions_exists(doc):
    found = ids_in(doc.read_text())
    assert found["control"] <= CONTROL_IDS, found["control"] - CONTROL_IDS
    assert found["risk"] <= RISK_IDS, found["risk"] - RISK_IDS
    assert found["use case"] <= USE_CASE_IDS, found["use case"] - USE_CASE_IDS


@pytest.mark.parametrize("doc", NEW_DOCS, ids=lambda p: p.name)
def test_new_documents_are_tied_to_the_controls(doc):
    # guards against the id check above passing because a document mentions nothing
    assert len(ids_in(doc.read_text())["control"]) >= 5


def test_documents_use_no_em_dashes():
    for doc in ALL_DOCS:
        assert "—" not in doc.read_text(), doc.name


def test_readme_lists_every_framework_document_and_the_dpia():
    readme = (ROOT / "README.md").read_text()
    for doc in [*FRAMEWORK.glob("*.md"), DPIA]:
        assert f"]({doc.relative_to(ROOT)})" in readme, doc.name


def test_standards_map_covers_the_new_documents():
    mapping = (FRAMEWORK / "07-standards-and-law.md").read_text()
    for target in ("08-supplier-assurance.md", "09-monitoring-fairness-and-drift.md", DPIA.name):
        assert target in mapping, target


# ---- the UC-05 DPIA -------------------------------------------------------------------


def uc05():
    return next(a for a in load()[1] if a.id == "UC-05")


def test_dpia_carries_the_register_facts_for_uc05():
    a = uc05()
    facts = {row[0]: row[1] for row in table_rows(section(DPIA.read_text(), "From the register"))}
    uc05_risks = sorted(r["risk_id"] for r in load_risks() if r["use_case"] == "UC-05")
    assert facts["Use case"] == f"{a.id} {a.name}"
    assert facts["Business owner"] == a.owner
    assert facts["Value"] == f"{a.value} of 10"
    assert facts["Feasibility"] == f"{a.feasibility} of 9"
    assert facts["Risk tier"] == "High" and a.tier == "high"
    assert facts["Rule that set the tier"] == "; ".join(a.reasons)
    assert facts["Decision"] == a.decision
    assert facts["Required controls"].startswith(f"{len(a.controls)} ")
    assert facts["Risks in the register"] == ", ".join(uc05_risks)


ROW_NUMBER = re.compile(r"^\d$")
CELL = re.compile(r"^(\w+) \((\d+)\)$")
RESIDUAL = re.compile(r"^(\w+) \((\d)\), (\w+) \((\d)\): (\w+) \((\d+)\)$")


def dpia_risks() -> dict[str, dict]:
    """Step 5 and step 6 rows of the DPIA, joined on the risk number."""
    text = DPIA.read_text()
    out: dict[str, dict] = {}
    for row in table_rows(section(text, "Step 5")):
        if not ROW_NUMBER.match(row[0]):
            continue
        (lw, li), (sw, si), (ow, oi) = (CELL.match(c).groups() for c in row[3:6])
        out[row[0]] = {
            "register": row[2],
            "inherent": (lw, int(li), sw, int(si), ow, int(oi)),
        }
    for row in table_rows(section(text, "Step 6")):
        if not ROW_NUMBER.match(row[0]):
            continue
        lw, li, sw, si, ow, oi = RESIDUAL.match(row[4]).groups()
        out[row[0]]["controls"] = set(row[2].split(", "))
        out[row[0]]["residual"] = (lw, int(li), sw, int(si), ow, int(oi))
        out[row[0]]["approved"] = row[5]
    return out


def test_dpia_has_a_measure_for_every_risk():
    risks = dpia_risks()
    assert len(risks) >= 2
    for n, r in risks.items():
        assert {"controls", "residual"} <= set(r), f"risk {n} has no step 6 row"
        assert r["approved"] in ("Yes", "No"), n


def test_dpia_applies_its_own_scales_consistently():
    for n, r in dpia_risks().items():
        for lw, li, sw, si, ow, oi in (r["inherent"], r["residual"]):
            assert LIKELIHOOD[li] == lw, n
            assert SEVERITY[si] == sw, n
            assert li * si == oi and overall(oi) == ow, n
        assert r["residual"][5] <= r["inherent"][5], n


def test_dpia_risks_match_the_risk_register():
    register = {r["risk_id"]: r for r in load_risks() if r["use_case"] == "UC-05"}
    risks = dpia_risks()
    linked = {r["register"]: r for r in risks.values() if r["register"] != "None"}
    # every UC-05 risk in the register is in the DPIA, and no other use case's risk is
    assert set(linked) == set(register)
    assert ids_in(DPIA.read_text())["risk"] == set(register)
    for rid, d in linked.items():
        reg = register[rid]
        assert d["inherent"][1::2] == (
            reg["likelihood"],
            reg["impact"],
            reg["inherent"],
        ), rid
        assert d["residual"][1::2] == (
            reg["residual_likelihood"],
            reg["residual_impact"],
            reg["residual"],
        ), rid
        # the DPIA can add measures, but cannot drop a control the register relies on
        assert set(reg["controls"]) <= d["controls"], rid


def test_dpia_only_relies_on_controls_uc05_must_have():
    required = set(uc05().controls)
    for n, r in dpia_risks().items():
        assert r["controls"] <= required, n
    assert ids_in(DPIA.read_text())["control"] <= required


def test_dpia_needs_ico_consultation_only_for_residual_high_risk():
    text = DPIA.read_text()
    residual_high = any(r["residual"][4] == "High" for r in dpia_risks().values())
    if residual_high:
        assert "consult the ICO before" in text
    else:
        assert "prior consultation with the ICO" in text and "is not needed" in text


def test_dpia_follows_the_ico_steps_and_says_it_is_invented():
    text = DPIA.read_text()
    steps = re.findall(r"^## Step (\d): (.+)$", text, re.M)
    assert steps == [
        ("1", "Identify the need for a DPIA"),
        ("2", "Describe the processing"),
        ("3", "Consultation process"),
        ("4", "Assess necessity and proportionality"),
        ("5", "Identify and assess risks"),
        ("6", "Identify measures to reduce risk"),
        ("7", "Sign off and record outcomes"),
    ]
    head = text[:600]
    assert "invented" in head and "not legal advice" in head


# ---- supplier assurance and monitoring ------------------------------------------------

LEVEL = ["Record", "Condition", "Blocks"]


def blocking_matrix() -> list[list[str]]:
    rows = table_rows(section(SUPPLIERS.read_text(), "Which answers block at each tier"))
    header = next(r for r in rows if r[:2] == ["#", "Topic"])
    assert header[2:] == ["Low", "Medium", "High"]
    return [r for r in rows if r[0].isdigit()]


def test_every_supplier_question_has_a_blocking_rule_at_every_tier():
    questions = [
        r for r in table_rows(section(SUPPLIERS.read_text(), "The questions")) if r[0].isdigit()
    ]
    matrix = blocking_matrix()
    assert [r[0] for r in matrix] == [r[0] for r in questions]
    for q in questions:
        assert q[2] and q[3], f"question {q[0]} needs evidence and a blocking answer"
    for r in matrix:
        assert all(c in LEVEL for c in r[2:]), r


def test_supplier_rules_never_get_more_lenient_as_the_tier_rises():
    for r in blocking_matrix():
        levels = [LEVEL.index(c) for c in r[2:]]
        assert levels == sorted(levels), r[1]


def test_every_monitoring_check_has_an_owner_named_in_the_lifecycle():
    lifecycle = (FRAMEWORK / "05-lifecycle-and-decision-rights.md").read_text()
    roles = {r[0] for r in table_rows(section(lifecycle, "Roles"))} - {"Role"}
    rows = table_rows(section(MONITORING.read_text(), "The checks"))
    header = rows[0]
    owner, control = header.index("Owner"), header.index("Control")
    checks = rows[1:]
    assert len(checks) >= 8
    for r in checks:
        assert r[owner] in roles, (r[0], r[owner])
        assert re.fullmatch(r"C\d{2}(, C\d{2})*", r[control]), r[0]


def test_monitoring_covers_the_live_controls_and_the_lifecycle_stages():
    text = MONITORING.read_text()
    for cid in ("C07", "C08", "C10", "C14", "C15", "C17"):
        assert cid in text, cid
    for stage in ("stage 2", "stage 3", "stage 4", "stage 5"):
        assert stage in text, stage
