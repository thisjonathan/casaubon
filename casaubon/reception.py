"""Readings of Cyril on John 6:53 in four texts of Maximus.

Each premise is a local editorial reading of a clause in the dossier.
Optional premises are decisions of the interpreter. These strings belong
only to this experiment and never enter the registered dialogue language.
"""
from dataclasses import dataclass
import json

from . import theory
from .corpus import Rule
from .registry import SOURCES


DOSSIER = SOURCES / "_reception" / "command-and-touch.json"

# The same permission may be applied in several texts. Evidence never travels
# between texts. In particular "division" in Op. 7 cannot supplement Op. 8.
BRIDGES = {
    "essential-is-divine": "Read the essential activity in Op. 7 as divine.",
    "lesson-as-referent": "Take the union taught by the phrase to be its referent.",
    "power-as-referent": "Identify the singular with the life-giving power alone.",
    "broad-exclusion": "Exclude even a reference to the divine activity alone.",
}

RULES = {
    "iron": Rule(("iron",), "life-by-touch", "The flesh gives life by union."),
    "coworker": Rule(("coworker",), "life-by-touch", "The united flesh gives life."),
    "flesh": Rule(("flesh",), "life-by-touch", "Life is given bodily through touch."),
    "two-means": Rule(("divine-both",), "life-by-touch", "One means is touch."),
    "identity": Rule(("same", "iron"), "divine-both",
                     "Read the activity shown in both means with the iron analogy."),
    "possession": Rule(("coworker", "division", "essential-is-divine"), "divine-both",
                       "The power working through touch is also divine in this reading."),
    "later": Rule(("divine",), "divine-both", "One divine power works in both ways."),
    "later-gloss": Rule(("divine",), "divine-referent",
                        "The reply identifies what Cyril calls one."),
    "distinct": Rule(("division",), "human-activity", "Touch manifests human activity."),
    "movement": Rule(("human",), "human-activity", "Human action is preserved."),
    "lesson": Rule(("union",), "shows-union", "The singular teaches union."),
    "composition": Rule(("shows-union", "lesson-as-referent"), "union-referent",
                        BRIDGES["lesson-as-referent"]),
    "power": Rule(("divine-both", "power-as-referent"), "divine-referent",
                  BRIDGES["power-as-referent"]),
    "scope": Rule(("restriction", "broad-exclusion"), "!divine-referent",
                  BRIDGES["broad-exclusion"]),
}
QUESTIONS = ("life-by-touch", "divine-both", "human-activity", "shows-union",
             "union-referent", "divine-referent")


def acts():
    """Fresh, independent records in the chronology proposed in the dossier."""
    records = json.loads(DOSSIER.read_text(encoding="utf-8"))["acts"]
    result = {row["id"]: row for row in records}
    if not result or len(result) != len(records):
        raise ValueError("Expected distinct reception records")
    return result


def _select(record, omit):
    keys = [c["key"] for c in record["clauses"]]
    available = frozenset(keys)
    omitted = frozenset(omit)
    evidence = {p for rule in RULES.values() for p in rule.premises}
    evidence.difference_update(BRIDGES, (rule.conclusion for rule in RULES.values()))
    if len(available) != len(keys) or not available <= evidence:
        raise ValueError("Unknown or repeated clause in the dossier")
    if not omitted <= available:
        raise ValueError(f"Unknown clause for {record['id']}")
    return available - omitted


@dataclass(frozen=True)
class Grounds:
    clauses: frozenset[str]
    bridges: frozenset[str]


def grounds(act, claim, *, omit=()):
    """Minimal clause and permission sets for a sign, including any opposition."""
    if claim not in QUESTIONS and claim not in {"!" + q for q in QUESTIONS}:
        raise ValueError(f"Unknown claim {claim!r}")
    clauses = _select(acts()[act], omit)
    basis = theory.supports(clauses.union(BRIDGES), RULES)
    return frozenset(Grounds(m & clauses, m.difference(clauses))
                     for m in basis.requirements.get(claim, ()))


def read(act, *, bridges=(), omit=()):
    """Evaluate one act. Omitting a clause withdraws its evidence only."""
    choices = frozenset(bridges)
    if not choices <= BRIDGES.keys():
        raise ValueError("Unknown editorial bridge")
    known = theory.closure(_select(acts()[act], omit) | choices, RULES)
    verdicts = {(True, False): "supported", (False, True): "opposed",
                (True, True): "both", (False, False): "open"}
    return {q: verdicts[q in known, "!" + q in known] for q in QUESTIONS}


def common_bridges(claim):
    """Least sets by inclusion enabling a proof in every text, even if opposed.

    An empty family means impossible. A family containing the empty set
    requires no optional inference. Combine permissions only after finding
    the separate proofs, so no document can borrow another's clauses.
    """
    family = {frozenset()}
    for act in acts():
        routes = grounds(act, claim)
        family = theory.minimal(prior | route.bridges for prior in family for route in routes)
    return frozenset(family)
