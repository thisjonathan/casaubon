"""Cyril on John 6:53 and his reception in four texts of Maximus.

read_cyril and cyril_grounds compare readings of the source independently.

Each premise is a local editorial reading of a clause in the dossier.
Optional premises are decisions of the interpreter. These strings belong
only to this experiment and never enter the registered dialogue language.
Use trial=COOPERATION_TRIAL to offer cooperation in Op. 7,
trial=MEDIUM_TRIAL to reduce the gloss in Op. 9 to mediated life, or
trial=PYRRHUS_TRIAL to distinguish quotation from endorsement in the reply.
COOPERATION_MEDIUM_TRIAL combines the first two changes.
Use trial=PYRRHUS_CONDITIONAL_TRIAL to fix efficacy in the reply while
leaving its gloss optional. CHRONOLOGY_TRIAL combines that reply with
COOPERATION_MEDIUM_TRIAL.
A reading selects the available permissions in bridges.
"""
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from itertools import combinations, product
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

# The trial changes the warrant for identity while retaining both clauses.
# Two rival assignments of the same expression cannot be selected together.
TRIAL_BRIDGES = {
    **BRIDGES,
    "iron-identifies-power": "Identify the shared activity with the power in the analogy.",
    "essential-is-human": "Take the essential activity to be proper to the flesh.",
}
_TRIAL_RULES = {
    **RULES,
    "identity": Rule(("same", "iron", "iron-identifies-power"), "divine-both",
                     TRIAL_BRIDGES["iron-identifies-power"]),
    "flesh-reading": Rule(("coworker", "division", "essential-is-human"), "flesh-essential",
                          TRIAL_BRIDGES["essential-is-human"]),
}
_RIVALS = frozenset({"essential-is-divine", "essential-is-human"})

# The united flesh is already in "coworker". The separate "union" clause
# concerns the lesson of the singular, not the source of the hand's power.
COOPERATION_TRIAL = "cooperation"
COOPERATION_BRIDGES = {
    **TRIAL_BRIDGES,
    "union-conveys-command-power": "The united flesh conveys the divine power of the command.",
}
_COOPERATION_RULES = {
    **_TRIAL_RULES,
    "cooperation": Rule(("coworker", "division", "union-conveys-command-power"), "divine-both",
                        COOPERATION_BRIDGES["union-conveys-command-power"]),
}


# Keep the dossier key for omission and grounds. Pyrrhus uses the same
# key for an independent, explicit identification and keeps the old rules.
MEDIUM_TRIAL = "medium"
MEDIUM_BRIDGES = {
    **TRIAL_BRIDGES,
    "medium-identifies-power": "Infer one divine power across the change of medium.",
    "retain-op9-gloss": "Retain the full identification in Op. 9.",
}
_OP9_RULES = {
    **_TRIAL_RULES,
    "mediated": Rule(("divine",), "life-by-touch", "The Word gives life through touch."),
    "medium": Rule(("divine", "medium-identifies-power"), "divine-both",
                   MEDIUM_BRIDGES["medium-identifies-power"]),
    "later": Rule(("divine", "retain-op9-gloss"), "divine-both", RULES["later"].reason),
    "later-gloss": Rule(("divine", "retain-op9-gloss"), "divine-referent",
                        RULES["later-gloss"].reason),
}


COOPERATION_MEDIUM_TRIAL = "cooperation-medium"
COOPERATION_MEDIUM_BRIDGES = COOPERATION_BRIDGES | MEDIUM_BRIDGES


# Keep the ordinary early readings fixed. The reply can endorse efficacy
# alone or the full dossier reading. Mere mention licenses neither.
PYRRHUS_TRIAL = "pyrrhus"
PYRRHUS_BRIDGES = {
    **BRIDGES,
    "endorse-efficacy": "Accept one divine power in command and touch in the reply.",
    "endorse-pyrrhus-gloss": "Accept the reply's full identification of Cyril's singular.",
}
_PYRRHUS_RULES = {
    **RULES,
    "efficacy": Rule(("divine", "endorse-efficacy"), "divine-both",
                     PYRRHUS_BRIDGES["endorse-efficacy"]),
    "later": Rule(("divine", "endorse-pyrrhus-gloss"), "divine-both", RULES["later"].reason),
    "later-gloss": Rule(("divine", "endorse-pyrrhus-gloss"), "divine-referent",
                        RULES["later-gloss"].reason),
}


# The ordinary "later" rule supplies efficacy whenever the clause survives.
PYRRHUS_CONDITIONAL_TRIAL = "pyrrhus-conditional"
PYRRHUS_CONDITIONAL_BRIDGES = {
    **BRIDGES,
    "endorse-pyrrhus-gloss": PYRRHUS_BRIDGES["endorse-pyrrhus-gloss"],
}
_PYRRHUS_CONDITIONAL_RULES = {**RULES, "later-gloss": _PYRRHUS_RULES["later-gloss"]}


CHRONOLOGY_TRIAL = "chronology"
CHRONOLOGY_BRIDGES = COOPERATION_MEDIUM_BRIDGES | PYRRHUS_CONDITIONAL_BRIDGES


def _program(trial, act=None):
    if trial == CHRONOLOGY_TRIAL:
        rules = {"op9": _OP9_RULES, "pyrrhus": _PYRRHUS_CONDITIONAL_RULES}
        return QUESTIONS + ("flesh-essential",), CHRONOLOGY_BRIDGES, rules.get(act, _COOPERATION_RULES)
    if trial == COOPERATION_MEDIUM_TRIAL:
        rules = _OP9_RULES if act == "op9" else _COOPERATION_RULES
        return QUESTIONS + ("flesh-essential",), COOPERATION_MEDIUM_BRIDGES, rules
    if trial == PYRRHUS_CONDITIONAL_TRIAL:
        rules = _PYRRHUS_CONDITIONAL_RULES if act == "pyrrhus" else RULES
        return QUESTIONS, PYRRHUS_CONDITIONAL_BRIDGES, rules
    if trial == PYRRHUS_TRIAL:
        return QUESTIONS, PYRRHUS_BRIDGES, _PYRRHUS_RULES if act == "pyrrhus" else RULES
    if trial == MEDIUM_TRIAL:
        rules = _OP9_RULES if act == "op9" else _TRIAL_RULES
        return QUESTIONS + ("flesh-essential",), MEDIUM_BRIDGES, rules
    if trial == COOPERATION_TRIAL:
        return QUESTIONS + ("flesh-essential",), COOPERATION_BRIDGES, _COOPERATION_RULES
    if isinstance(trial, str):
        raise ValueError(f"Unknown reception trial {trial!r}")
    if trial:
        return QUESTIONS + ("flesh-essential",), TRIAL_BRIDGES, _TRIAL_RULES
    return QUESTIONS, BRIDGES, RULES


def _choices(bridges, available):
    choices = frozenset(bridges)
    if not choices <= available.keys():
        raise ValueError("Unknown editorial bridge")
    if _RIVALS <= choices:
        raise ValueError("Choose at most one reading of the essential activity")
    return choices


def acts():
    """Fresh, independent records in the chronology proposed in the dossier."""
    records = json.loads(DOSSIER.read_text(encoding="utf-8"))["acts"]
    result = {row["id"]: row for row in records}
    if not result or len(result) != len(records):
        raise ValueError("Expected distinct reception records")
    return result


def _select(record, omit, permissions, rules):
    keys = [c["key"] for c in record["clauses"]]
    available = frozenset(keys)
    omitted = frozenset(omit)
    evidence = {p for rule in rules.values() for p in rule.premises}
    evidence.difference_update(permissions, (rule.conclusion for rule in rules.values()))
    if len(available) != len(keys) or not available <= evidence:
        raise ValueError("Unknown or repeated clause in the dossier")
    if not omitted <= available:
        raise ValueError(f"Unknown clause for {record['id']}")
    return available - omitted


@dataclass(frozen=True)
class Grounds:
    clauses: frozenset[str]
    bridges: frozenset[str]


def grounds(act, claim, *, omit=(), trial=False):
    """Minimal clause and permission sets for a sign, including any opposition."""
    questions, available, rules = _program(trial, act)
    _check_claim(claim, questions)
    clauses = _select(acts()[act], omit, available, rules)
    return _grounds(claim, clauses, available, rules)


def _check_claim(claim, questions):
    if claim not in questions and claim not in {"!" + q for q in questions}:
        raise ValueError(f"Unknown claim {claim!r}")


def _grounds(claim, clauses, available, rules):
    basis = theory.supports(clauses.union(available), rules)
    return frozenset(Grounds(m & clauses, m.difference(clauses))
                     for m in basis.requirements.get(claim, ()) if not _RIVALS <= m)


def _evaluate(act, questions, available, rules, bridges, omit, grants=()):
    choices = _choices(bridges, available)
    clauses = _select(acts()[act], omit, available, rules)
    return _answers(questions, clauses.union(choices, grants), rules)


def _answers(questions, inputs, rules):
    known = theory.closure(inputs, rules)
    verdicts = {(True, False): "supported", (False, True): "opposed",
                (True, True): "both", (False, False): "open"}
    return {q: verdicts[q in known, "!" + q in known] for q in questions}


def read(act, *, bridges=(), omit=(), trial=False):
    """Evaluate one act. trial=True makes the iron inference optional."""
    return _evaluate(act, *_program(trial, act), bridges, omit)


_COWORKER_CUES = frozenset({"possessive", "proper-acts"})
_TRANSFER_RULES = {
    "person": Rule(("possessive",), "permissive", "Accept personal attribution alone."),
    "acts": Rule(("possessive", "proper-acts"), "relative",
                 "Require touch and voice as proper acts."),
    "context": Rule(("possessive", "proper-acts", "division"), "contextual",
                    "Require the distribution of signs too."),
}


def flesh_attribution(act, *, omit=()):
    """Does essential activity belong to the flesh, directly or by each transfer?

    Only here may omit remove possessive or proper-acts separately in op7.
    Removing coworker withholds both. All three readers accept direct evidence
    in op8. The iron trial's flesh-essential concerns only the wording of op7.
    """
    questions = ("direct", "permissive", "relative", "contextual")
    omitted = frozenset(omit)
    cues = _COWORKER_CUES if act == "op7" else frozenset()
    clauses = _select(acts()[act], omitted - cues, BRIDGES, RULES)
    if act == "op8" and "human" in clauses:
        return dict.fromkeys(questions, "supported")
    if "coworker" in clauses:
        clauses |= cues - omitted
    return _answers(questions, clauses, _TRANSFER_RULES)


# The dossier's source.context supplies the stories and union. The promise
# is John 6:54 on the meal reading, separately removable from that summary.
_CYRIL_CLAUSES = frozenset({"girl", "nain", "union", "promise"})
_CYRIL_QUESTIONS = ("life-by-touch", "life-through-flesh", "receives-life")
CYRIL_BRIDGES = {
    "rank-contact": "Receiving the flesh is closer contact than touching it.",
    "transfer-life": "The benefit at the lesser contact carries over to the meal.",
    "apply-property": "Apply the life-giving property by union directly to the meal.",
}
_CYRIL_RULES = {
    "girl": Rule(("girl", "union"), "life-by-touch", "The hand communicates life."),
    "nain": Rule(("nain", "union"), "life-by-touch", "Even touch of the bier suffices."),
    "comparison": Rule(("life-by-touch", "rank-contact", "transfer-life"),
                       "life-through-flesh", "Argue from lesser to greater contact."),
    "property": Rule(("union", "apply-property"), "life-through-flesh",
                     CYRIL_BRIDGES["apply-property"]),
    "consequence": Rule(("life-through-flesh",), "receives-life",
                        "The explanation entails the benefit."),
    "promise": Rule(("promise",), "receives-life", "John 6:54 promises life."),
}


def _cyril_clauses(omit):
    omitted = frozenset(omit)
    if not omitted <= _CYRIL_CLAUSES:
        raise ValueError("Unknown clause for Cyril")
    return _CYRIL_CLAUSES - omitted


def read_cyril(*, bridges=(), omit=()):
    """Assess touch, the explanation through the flesh and receipt of life."""
    inputs = _cyril_clauses(omit) | _choices(bridges, CYRIL_BRIDGES)
    return _answers(_CYRIL_QUESTIONS, inputs, _CYRIL_RULES)


def cyril_grounds(claim, *, omit=()):
    """Minimal grounds across all source permissions for the retained evidence."""
    _check_claim(claim, _CYRIL_QUESTIONS)
    return _grounds(claim, _cyril_clauses(omit), CYRIL_BRIDGES, _CYRIL_RULES)


def early_orders(*, bridges=(), trial=False):
    """Return question rows for each order of 8 and 7 before Pyrrhus and 9.

    Read each full selection once under the same permissions. The swap tests
    sensitivity to the proposed dates without changing any local evidence.
    """
    choices = frozenset(bridges)
    works = ("op8", "op7", "pyrrhus", "op9")
    readings = {work: read(work, bridges=choices, trial=trial) for work in works}
    return {
        order: {q: tuple(readings[work][q] for work in order) for q in readings["op8"]}
        for order in (works, ("op7", "op8", "pyrrhus", "op9"))
    }


def op8_reference(*, bridges=(), omit=(), grant_joint=False):
    """Compare manifestation, two activities in union, literal identity and divine reference.

    grant_joint supplies the second reading directly for this comparison alone.
    No rule runs from reference back to manifestation, and neither sign of
    literal identity has a warrant in the selected clauses.
    """
    questions = ("shows-union", "union-referent", "union-itself", "divine-referent")
    grants = ("union-referent",) if grant_joint else ()
    return _evaluate("op8", questions, BRIDGES, RULES, bridges, omit, grants)


def distinguishing_bridges(question, left, right, *, trial=False, admissible=None, min_works=1):
    """Minimal common additions distinguishing the readings in at least min_works texts.

    Observe each work separately with all clauses retained. Supply a finite
    iterable of additions, or None for all compatible additions. Each set is
    added intact to both starts and must be compatible with each separately.
    Count each work once, even if both signs differ. An empty result means
    no permitted addition meets the positive integer threshold.
    {frozenset()} means the empty addition is permitted and suffices.
    """
    return theory.minimal(_separating_offers(question, left, right, trial, admissible, min_works))


def _separating_offers(question, left, right, trial, admissible, min_works=1):
    """Keep every successful supplied offer, including strict supersets."""
    questions, available, _ = _program(trial)
    if question not in questions:
        raise ValueError(f"Unknown question {question!r}")
    if type(min_works) is not int or min_works < 1:
        raise ValueError("min_works must be a positive integer")
    starts = (_choices(left, available), _choices(right, available))

    def compatible(addition):
        return all(not _RIVALS <= start | addition for start in starts)

    works = []
    for act in acts():
        signs = []
        for sign in (question, "!" + question):
            routes = [g.bridges for g in grounds(act, sign, trial=trial)]
            signs.append(tuple(theory.residual(routes, start) for start in starts))
        works.append(signs)

    def differs(signs, addition):
        return any(any(r <= addition for r in a) != any(r <= addition for r in b)
                   for a, b in signs)

    if admissible is None:
        if min_works > len(works):
            return frozenset()
        # Every success contains one proof of a differing sign per chosen
        # work. Shrinking to their union cannot give the other side that sign.
        requests = [{r for a, b in signs for r in a | b} for signs in works]
        candidates = {frozenset().union(*proofs)
                      for group in combinations(requests, min_works)
                      for proofs in product(*group)}
    else:
        candidates = {_choices(s, available) for s in admissible}

    # A union or a complete offer can supply the other reader's proof too.
    return frozenset(s for s in candidates if compatible(s)
                     and sum(differs(signs, s) for signs in works) >= min_works)


@dataclass(frozen=True)
class AgreementObstruction:
    """The middle reader agrees with both endpoints, which differ on offer."""
    readers: tuple[str, str, str]
    offer: frozenset[str]
    works: frozenset[str]


def _obstruction(question, starts, a, b, c, offer, trial):
    works = frozenset(work for work in acts()
                      if read(work, bridges=starts[a] | offer, trial=trial)[question]
                      != read(work, bridges=starts[c] | offer, trial=trial)[question])
    return AgreementObstruction((a, b, c), offer, works)


def reader_partition(question: str, readers: Mapping[str, Iterable[str]], *,
                     admissible: Iterable[Iterable[str]], trial=False
                     ) -> frozenset[frozenset[str]] | AgreementObstruction:
    """Return a frozenset of reader blocks or an AgreementObstruction.

    Map names to starting permissions. Compare each pair on every supplied
    addition compatible with both starts, observing each work separately.
    No shared offer means vacuous agreement. Include the empty addition
    to compare the initial readings too.
    """
    questions, available, _ = _program(trial)
    if question not in questions:
        raise ValueError(f"Unknown question {question!r}")
    starts = {name: _choices(start, available) for name, start in readers.items()}
    offers = tuple(_choices(s, available) for s in admissible)
    neighbors = {name: {name} for name in starts}
    separators = {}
    for a, c in combinations(starts, 2):
        differences = distinguishing_bridges(question, starts[a], starts[c],
                                             trial=trial, admissible=offers)
        if differences:
            separators[a, c] = min(differences, key=lambda s: (len(s), sorted(s)))
        else:
            neighbors[a].add(c)
            neighbors[c].add(a)

    # A nonedge with a common neighbor witnesses failure of transitivity.
    for (a, c), offer in separators.items():
        shared = neighbors[a] & neighbors[c]
        if shared:
            b = next(name for name in starts if name in shared)
            return _obstruction(question, starts, a, b, c, offer, trial)
    # In a union of cliques each closed neighborhood is its entire block.
    return frozenset(frozenset(group) for group in neighbors.values())


@dataclass(frozen=True)
class WithdrawalFailure:
    """A retained family, including the baseline, and its failed comparison."""
    offers: frozenset[frozenset[str]]
    obstruction: AgreementObstruction


def withdrawal_failure(question: str, readers: Mapping[str, Iterable[str]], *,
                       baseline: Iterable[Iterable[str]], optional: Iterable[Iterable[str]],
                       trial=False) -> WithdrawalFailure | None:
    """Return None if every retention of optional offers admits an exact partition.

    Each offer is a separate test from the same starts. Include the empty
    addition in baseline to make the starting answers mandatory. Validate
    all offers before returning even if the baseline already fails.
    """
    _, available, _ = _program(trial)
    starts = {name: _choices(start, available) for name, start in readers.items()}
    fixed = frozenset(_choices(s, available) for s in baseline)
    extras = dict.fromkeys(_choices(s, available) for s in optional)

    # Agreement on a union is the intersection of the component relations.
    # Intersections preserve equivalence, so a failure needs at most one extra.
    def families():
        yield fixed
        for offer in extras:
            if offer not in fixed:
                yield fixed | {offer}

    for family in families():
        result = reader_partition(question, starts, admissible=family, trial=trial)
        if isinstance(result, AgreementObstruction):
            return WithdrawalFailure(family, result)
    return None


@dataclass(frozen=True)
class MinimumWithdrawal:
    """Fewest whole offers removed from the full family and a surviving witness."""
    removed: frozenset[frozenset[str]]
    obstruction: AgreementObstruction


def minimum_withdrawal(question: str, readers: Mapping[str, Iterable[str]], *,
                       baseline: Iterable[Iterable[str]], optional: Iterable[Iterable[str]],
                       trial=False) -> MinimumWithdrawal | None:
    """Minimize distinct optional offers withdrawn while keeping the baseline.

    Return None if every retention admits a partition. An empty removal set
    witnesses failure on the full family. Offers in both inputs are fixed.
    """
    questions, available, _ = _program(trial)
    if question not in questions:
        raise ValueError(f"Unknown question {question!r}")
    starts = {name: _choices(start, available) for name, start in readers.items()}
    fixed = frozenset(_choices(s, available) for s in baseline)
    full = fixed.union(_choices(s, available) for s in optional)
    separators = {}
    for a, c in combinations(starts, 2):
        separators[a, c] = separators[c, a] = _separating_offers(
            question, starts[a], starts[c], trial, full)

    best = None
    for a, c in combinations(starts, 2):
        for b in starts:
            if b == a or b == c:
                continue
            # Every failure through b must remove at least this union.
            removed = separators[a, b] | separators[b, c]
            if not removed.isdisjoint(fixed):
                continue
            if best is not None and len(removed) >= len(best.removed):
                continue
            surviving = separators[a, c] - removed
            if surviving:
                offer = min(surviving, key=lambda s: (len(s), sorted(s)))
                witness = _obstruction(question, starts, a, b, c, offer, trial)
                best = MinimumWithdrawal(removed, witness)
                if not removed:
                    return best
    return best


def profile_bridges(required: Iterable[tuple[str, str]], *,
                    forbidden: Iterable[tuple[str, str]] = (),
                    trial=False, given=(), admissible=None):
    """Minimal shared additions proving every required and no forbidden sign.

    Each pair is (work, sign), with ! marking a denial. Unlisted signs
    are unconstrained. Keep all local clauses. If supplied, admissible
    lists complete assignments, of which only extensions of given qualify.
    An empty family means impossible, {frozenset()} needs no addition.
    """
    _, available, _ = _program(trial)
    given = _choices(given, available)
    works = acts()

    def routes(work, sign):
        if work not in works:
            raise ValueError(f"Unknown work {work!r}")
        return {g.bridges for g in grounds(work, sign, trial=trial)}

    proofs = {given}
    for work, sign in required:
        local = routes(work, sign)
        unions = (prior | route for prior in proofs for route in local)
        proofs = theory.minimal(s for s in unions if not _RIVALS <= s)
    blocks = {route for work, sign in forbidden for route in routes(work, sign)}

    # Shrinking to a proof cannot introduce a forbidden sign, but the
    # smaller assignment may itself be absent from a supplied family.
    candidates = proofs
    if admissible is not None:
        choices = (_choices(s, available) for s in admissible)
        candidates = (s for s in choices if any(p <= s for p in proofs))
    return theory.residual((s for s in candidates if not any(b <= s for b in blocks)), given)


def ordered_profile_bridges(orders: Iterable[Iterable[str]],
                            required: Iterable[tuple[int, str]], *,
                            forbidden: Iterable[tuple[int, str]] = (),
                            trial=False, given=(), admissible=None):
    """Minimal shared additions satisfying a positional profile in every order.

    Supply at least one permutation of all work IDs. Each (zero-based
    position, sign) constrains every work occupying that position in any
    supplied order. Other arguments have the meanings in profile_bridges.
    """
    works = acts()
    occupants = [set() for _ in works]
    for order in orders:
        row = tuple(order)
        if len(row) != len(works) or set(row) != works.keys():
            raise ValueError("Expected each receiving work exactly once per order")
        for column, work in zip(occupants, row):
            column.add(work)
    if not occupants[0]:
        raise ValueError("Expected at least one work order")

    def translate(pairs):
        for position, sign in pairs:
            if type(position) is not int or not 0 <= position < len(works):
                raise ValueError(f"Invalid work position {position!r}")
            for work in occupants[position]:
                yield work, sign

    return profile_bridges(translate(required), forbidden=translate(forbidden),
                           trial=trial, given=given, admissible=admissible)


def common_bridges(claim, *, trial=False, given=()):
    """Minimal additions to given permissions proving a sign in every text.

    An empty family means impossible. A family containing the empty set
    requires no further permission. Combine permissions only after finding
    the separate proofs, so no document can borrow another's clauses.
    """
    return profile_bridges(((act, claim) for act in acts()), trial=trial, given=given)


def unopposed_bridges(claim, *, trial=False, given=(), admissible=None):
    """Minimal additions proving claim everywhere and its opposite nowhere.

    Supply a finite iterable of complete permission sets, or None for all
    compatible choices. Only sets extending given qualify. An empty family
    means impossible, while {frozenset()} means given already works.
    """
    works = acts()
    opposite = claim[1:] if claim.startswith("!") else "!" + claim
    return profile_bridges(((act, claim) for act in works),
                           forbidden=((act, opposite) for act in works),
                           trial=trial, given=given, admissible=admissible)


def _joint_withdrawals(joint, given, allowed_cuts, claim, opposite, trial):
    """Yield every successful withdrawal before comparing complete rows."""
    _, available, _ = _program(trial)
    works = acts()
    proofs = {a: grounds(a, claim, trial=trial) for a in works}
    objections = {a: grounds(a, opposite, trial=trial) for a in works}
    for row in joint:
        if not isinstance(row, Mapping) or row.keys() != works.keys():
            raise ValueError("Expected one permission assignment for each work")
        # Validate every coordinate, even if another already rules out the row.
        try:
            kept = {a: _choices(row[a], available) for a in works}
        except TypeError as error:
            raise ValueError("Expected an iterable of permissions per work") from error
        if all(s <= given and (allowed_cuts is None or given - s in allowed_cuts)
               and any(g.bridges <= s for g in proofs[a])
               and not any(g.bridges <= s for g in objections[a])
               for a, s in kept.items()):
            yield frozenset((a, b) for a, s in kept.items() for b in given - s)


def local_exceptions(claim, *, given, trial=False, admissible=None, joint=None):
    """Minimal (act, permission) withdrawals leaving only the requested sign.

    Start every act with the same valid assignment and retain all clauses.
    Each act may retain any subset of given allowed by the optional finite
    family admissible. Choices are independent unless joint supplies a finite
    iterable of mappings from every act ID to its retained permissions.
    When both restrictions are supplied, each row must satisfy both.
    An empty family means impossible. A single empty set needs no exception.
    """
    _, available, _ = _program(trial)
    given = _choices(given, available)
    allowed_cuts = None
    if admissible is not None:
        # Validate even ineligible assignments and reuse one-shot iterables.
        choices = (_choices(s, available) for s in admissible)
        allowed_cuts = {given - s for s in choices if s <= given}
    opposite = claim[1:] if claim.startswith("!") else "!" + claim
    if joint is not None:
        return theory.minimal(_joint_withdrawals(joint, given, allowed_cuts, claim, opposite, trial))
    repairs = {frozenset()}
    for act in acts():
        proofs = [g.bridges for g in grounds(act, claim, trial=trial) if g.bridges <= given]
        if not proofs:
            return frozenset()

        # Every withdrawal breaking all opposing proofs contains a minimal cut.
        cuts = {frozenset()}
        for objection in grounds(act, opposite, trial=trial):
            if objection.bridges <= given:
                cuts = theory.minimal(cut | {b} for cut in cuts for b in objection.bridges)
        if admissible is not None:
            # A minimal cut may require further withdrawals under the policy.
            cuts = theory.minimal(extra for extra in allowed_cuts
                                  if any(cut <= extra for cut in cuts))
        # Larger cuts cannot revive a lost proof of the requested sign.
        local = [frozenset((act, b) for b in cut) for cut in cuts
                 if any(proof.isdisjoint(cut) for proof in proofs)]
        # Act labels make these coordinates disjoint, preserving minimality.
        repairs = {prior | extra for prior in repairs for extra in local}
        if not repairs:
            break
    return frozenset(repairs)
