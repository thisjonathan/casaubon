"""Local readings in docs/history/divine-plurals.md and babel.md."""

from dataclasses import dataclass, field, replace
from itertools import product
from typing import NamedTuple

from .corpus import Rule
from .explore import Model
from .theory import Basis, compatible, minimal, obstruction, supports


@dataclass
class VerseChoice:
    """Verse numbers are local to one chapter. Verbs are editorial glosses."""
    chapter: int
    plural: int
    verb: str | None
    singulars: dict[int, str | None]
    cited: int | None


@dataclass(frozen=True)
class VerseAssessment:
    later: bool
    nearby: bool
    same_verb: bool | None


def verse_choices() -> dict[tuple[str, int], VerseChoice]:
    """Selected replies to the multiple gods objection, keyed by reader and chapter."""
    return {
        ("Sanhedrin 38b", 1): VerseChoice(1, 26, "make", {27: "create"}, 27),
        ("Sanhedrin 38b", 11): VerseChoice(
            11, 7, "descend", {5: "descend", 8: "scatter"}, 5),
        ("Genesis Rabbah 8.9", 1): VerseChoice(1, 26, "make", {27: "create"}, 27),
    }


def assess_verse(choice: VerseChoice, *,
                 extra_verbs: tuple[str | None, ...] = ()) -> VerseAssessment | None:
    """Compare the cited reply with the first invitation verb and any trial glosses.

    A known match suffices. A mismatch requires every gloss to be known.
    Extra verbs never supply a citation or extend the inventory of singulars.
    """
    if choice.cited is None:
        return None
    if choice.cited not in choice.singulars:
        raise ValueError("Cited verse is outside the supplied singulars")
    distance = choice.cited - choice.plural
    reply = choice.singulars[choice.cited]
    verbs = (choice.verb, *extra_verbs)
    same = None
    if reply is not None:
        if reply in verbs:
            same = True
        elif None not in verbs:
            same = False
    return VerseAssessment(distance > 0, abs(distance) <= 2, same)


@dataclass(frozen=True)
class CitationComparison:
    nearby_covers: bool | None
    conflict: tuple[tuple[int, int], ...] | None


def compare_citations(*choices: VerseChoice) -> CitationComparison:
    """Compare one discussion's recorded replies, one invitation per chapter.

    Coverage tests only citations. Exact selection requires one Boolean per
    profile, with False meaning omitted from this list. Return a minimal
    conflict, () for a fit, or None if incomplete profiles prevent a verdict.
    With no recorded replies both answers are unknown.
    """
    constraints = {}
    nearby = []
    chapters = set()
    incomplete = False
    for choice in choices:
        cited = assess_verse(choice)
        if cited is None:
            continue
        if choice.chapter in chapters:
            raise ValueError("Expected one recorded reply per chapter")
        chapters.add(choice.chapter)
        nearby.append(cited.nearby)
        for verse in choice.singulars:
            profile = assess_verse(replace(choice, cited=verse))
            if profile.same_verb is None:
                incomplete = True
                continue
            constraints[choice.chapter, verse] = [{profile: verse == choice.cited}]

    if not nearby:
        return CitationComparison(None, None)
    conflict = obstruction(constraints)
    if conflict is None and not incomplete:
        conflict = ()
    return CitationComparison(all(nearby), conflict)


def preferred_verses(choice: VerseChoice, *,
                     extra_verbs: tuple[str | None, ...] = ()) -> frozenset[int] | None:
    """Predict independently of the citation, keeping every verb match.

    Fall back to the whole inventory only if every candidate is a known
    mismatch. Return None if any comparison is unresolved.
    """
    matches = set()
    for verse in choice.singulars:
        score = assess_verse(replace(choice, cited=verse), extra_verbs=extra_verbs)
        if score.same_verb is None:
            return None
        if score.same_verb:
            matches.add(verse)
    return frozenset(matches or choice.singulars)


def creation_replies() -> dict[str, dict[str, set[str]]]:
    """Keep turns within one discussion. Only the midrash names two audiences."""
    choices = verse_choices()

    def citation(reader):
        row = choices[reader, 1]
        return {"cites_1_27"} if (row.plural, row.cited) == (26, 27) else set()

    return {
        "Genesis Rabbah 8.9": {
            "visitors": citation("Genesis Rabbah 8.9") | {"singular_possessive"},
            "students": {"first_pair_distinguished", "later_man_woman_presence"},
        },
        "Sanhedrin 38b": {
            "objection": citation("Sanhedrin 38b"),
            "why_plural": {"household_consultation"},
        },
    }


def adequacy_rules(*, allow_later_generation: bool) -> dict[str, Rule]:
    """Score the supplied material. Only a single turn can witness both tasks
    in one reply. A pool can cover both tasks across different replies.
    """
    rules = {
        "singular": Rule(("cites_1_27",), "rebuttal",
                         "The cited singular challenges the inference to several gods."),
        "consultation": Rule(("household_consultation",), "explanation",
                             "Consulting the household gives a reason for plural speech."),
        "together": Rule(("rebuttal", "explanation"), "both_tasks",
                         "The material under review meets both tests."),
    }
    if allow_later_generation:
        rules["generation"] = Rule(
            ("first_pair_distinguished", "later_man_woman_presence"), "explanation",
            "The wording can anticipate how subsequent humans come to be.")
    return rules


@dataclass
class CreationExplanations:
    """reply_sets[discussion][reason] lists all inclusion-minimal reply covers."""

    reasons: frozenset[frozenset[str]]
    witnesses: dict[str, frozenset[frozenset[str]]]
    reply_sets: dict[str, dict[frozenset[str], frozenset[frozenset[str]]]] = field(
        default_factory=dict)

    def assignments(self, *, exclusive: bool = False) -> frozenset | None:
        """Select at least one witnessed reason per discussion.

        Return None for missing evidence. An empty join means every discussion
        has evidence but no allowed selection covers them all.
        """
        if not all(self.witnesses.values()):
            return None
        families = [[{reason: True} for reason in options]
                    for options in self.witnesses.values()]
        # Complete the choices over the reasons available under this reading.
        families.append([dict(zip(self.reasons, values))
                         for values in product((False, True), repeat=len(self.reasons))
                         if not exclusive or sum(values) <= 1])
        return compatible(families)


def _supplier_covers(rows, suppliers) -> frozenset[frozenset[str]]:
    """Choose one supplier per row and discard strict supersets."""
    return minimal(product(*(suppliers[row] for row in rows)))


def creation_explanations(replies: dict[str, dict[str, set[str]]], *,
                          allow_later_generation: bool) -> CreationExplanations:
    """Pool turns only within each discussion, keeping the input vocabulary fixed."""
    inputs = set().union(*(turn for turns in creation_replies().values()
                           for turn in turns.values()))
    rules = adequacy_rules(allow_later_generation=allow_later_generation)
    reasons = supports(inputs, rules).requirements["explanation"]
    reply_sets = {}
    for name, turns in replies.items():
        grants = set().union(*turns.values())
        if not grants <= inputs:
            raise ValueError("Use only direct creation reply grants")
        suppliers = {p: [reply for reply, given in turns.items() if p in given]
                     for p in grants}
        reply_sets[name] = {
            reason: _supplier_covers(reason, suppliers)
            for reason in reasons if reason <= grants
        }
    witnesses = {name: frozenset(covers) for name, covers in reply_sets.items()}
    return CreationExplanations(reasons, witnesses, reply_sets)


def _responses(basis: Basis, questions: tuple[str, ...], initial: set[str] | frozenset[str],
               withdraw: str | None) -> tuple[frozenset[str], frozenset[str]]:
    """Recompute signed answers from the remaining inputs after withdrawal."""
    def answers(given):
        report = basis.report(given, questions)
        return frozenset(
            sign for question, pair in zip(questions, report)
            for sign, requests in zip((question, "!" + question), pair)
            if frozenset() in requests
        )

    active = answers(initial)
    return active, active if withdraw is None else answers(initial - {withdraw})


def samlai_supports() -> Basis:
    """Use the two replies in Genesis Rabbah 8.9 with two editorial permissions.

    Transposition deliberately tests what is lost by collapsing the occasions.
    Neither permission belongs to the recorded replies.
    """
    turns = creation_replies()["Genesis Rabbah 8.9"]
    inputs = turns["visitors"] | turns["students"] | {"anticipate_generation", "transpose_to_adam"}
    return supports(inputs, {
        "singular": adequacy_rules(allow_later_generation=False)["singular"],
        "generation": Rule(("first_pair_distinguished", "later_man_woman_presence"),
                           "later_generation", "The three participate in later generation."),
        "prospective": Rule(("later_generation", "anticipate_generation"), "explanation",
                            "The plural looks ahead to the birth of descendants."),
        "transpose": Rule(("later_generation", "transpose_to_adam"), "adam_participation",
                          "Give the same three a part in forming Adam."),
        "formation": Rule(("adam_participation",), "explanation",
                          "Several participants in Adam's formation explain the plural."),
    })


def samlai_responses(given: set[str] | frozenset[str]) -> tuple[
        frozenset[str], frozenset[str]]:
    """Compare the supplied readings before and after withholding transposition."""
    questions = ("rebuttal", "later_generation", "adam_participation", "explanation")
    return _responses(samlai_supports(), questions, given, "transpose_to_adam")


# Binary rows relate speaker to addressee, principal to adviser, or
# maker to product. Ternary rows keep both parties and the work in view.
_ARITIES = {
    "addresses": 2, "consults": 2, "exemplary": 2, "makes": 2, "excludes_making": 2,
    "delegates": 3, "joint": 3, "needs": 3, "denies_need": 3, "rejects_help": 3,
}


def _scene(*, products=(), **facts) -> Model:
    tables = {name: set() for name in _ARITIES}
    tables.update(facts)
    vertices = set(products) | {v for rows in tables.values() for row in rows for v in row}
    return Model(tuple(sorted(vertices)), tables, arities=_ARITIES)


def readings() -> dict[str, Model]:
    """Fresh tables for each trial. Missing rows supply no negative evidence."""
    work = ("Father", "powers", "entrusted work")
    return {
        "Confusion 175": _scene(
            delegates={work}, denies_need={work}),
        "Flight 68–72": _scene(
            addresses={("God", "powers")},
            delegates={("God", "powers", "mortal part")},
            makes={("powers", "mortal part"), ("God", "rational part")}),
        "Genesis Rabbah 8.4–5": _scene(
            consults={("God", "angels")}),
        # The possible work is a question. Even address is a separate concession.
        "Genesis Rabbah 8.8": _scene(
            products=("a part",), consults={("God", "inferior")},
            exemplary={("God", "inferior")}),
        "marcellus 2.2.37": _scene(
            addresses={("Father", "Word")},
            joint={("Father", "Word", "human")}),
        "Against Julian I.32–33": _scene(
            addresses={("Trinity", "Trinity")},
            rejects_help={("maker", "other gods", "human")},
            denies_need={("maker", "other gods", "human")}),
    }


def image_supports() -> Basis:
    """Test whose image the human bears in a variant of I.32–33.

    Keep F and S (Father and Son) fixed. H adds one outsider. A reports
    address and E assistance by that same outsider on the same occasion
    for the same human. The editor grants a, e, both, j or none.
    """
    return supports({"F", "S", "A", "E", "a", "e", "j"}, {
        "address": Rule(("A", "a"), "H", "An invitation suffices."),
        "help": Rule(("E", "e"), "H", "Helping make the human suffices."),
        "joint": Rule(("A", "E", "j"), "H", "Invitation and help together suffice."),
    })


class ImageWitnesses(NamedTuple):
    """Outsiders whose image each editorial inference would attribute to the human."""
    no_bridge: frozenset[str]
    address: frozenset[str]
    help: frozenset[str]
    either: frozenset[str]
    both: frozenset[str]


def image_witnesses(addresses: set[tuple[str, str, str]],
                    helps: set[tuple[str, str, str]], *,
                    occasion: str, product: str) -> ImageWitnesses:
    """Test positive (outsider, occasion, product) reports for one speaker.

    The caller supplies only outsiders in a hypothetical reading of I.32–33.
    An empty result leaves the attribution undecided.
    """
    def participants(rows):
        return frozenset(who for who, when, what in rows
                         if when == occasion and what == product)

    invited = participants(addresses)
    contributors = participants(helps)
    return ImageWitnesses(frozenset(), invited, contributors,
                          invited | contributors, invited & contributors)


class ProductionAssessment(NamedTuple):
    reason: bool
    forecast: bool
    execution: str | None


def assess_production(scene: Model, task: tuple[str, str, str], *,
                      bridge: bool = False) -> ProductionAssessment:
    """Test one speaker, proposed addressee and product on one occasion.

    The editorial bridge predicts this work for the addressed adviser.
    Without that address the execution comparison is inapplicable.
    """
    speaker, adviser, product = task
    pair = (speaker, adviser)
    facts = scene.relations
    reason = pair in facts["consults"] and pair in facts["exemplary"]
    if pair not in facts["addresses"]:
        return ProductionAssessment(reason, False, None)

    work = (adviser, product)
    execution = {
        (False, False): "silent",
        (True, False): "attributed",
        (False, True): "excluded",
        (True, True): "conflict",
    }[work in facts["makes"], work in facts["excludes_making"]]
    return ProductionAssessment(reason, reason and bridge, execution)


def heart_trials() -> dict[str, Model]:
    """Alternative bearers for the adviser in Genesis Rabbah 8.3."""
    return {
        "separate": _scene(consults={("God", "heart")}),
        "shared": _scene(consults={("God", "God")}),
    }


class Consultation(NamedTuple):
    """Independent witnesses for one principal. Absence supplies no denial."""
    reflexive: bool
    distinct_adviser: bool


def assess_consultation(scene: Model, principal: str) -> Consultation:
    rows = scene.relations["consults"]
    return Consultation(
        (principal, principal) in rows,
        any(p == principal and adviser != p for p, adviser in rows),
    )


class ConsultationOrder(NamedTuple):
    """Event ranks for Genesis Rabbah 8.4–5. Equal ranks indicate a tie."""
    onset: int
    completion: int
    announcement: int
    assent: int | None = None

    @property
    def prior_assent(self) -> bool | None:
        """An unreported assent leaves priority undecided."""
        return None if self.assent is None else self.assent < self.completion


def consultation_orders(assent: str | None = None, *, prior_counsel: bool = False,
                        completed_before_announcement: bool = True) -> set[ConsultationOrder]:
    """Trial chronologies for one debate, independent of the consultation row.

    Closing assent follows the announcement. Both an individual reply and
    a binding decision that permits continued dissent need only follow the
    onset of debate. By default no assent event is supplied.
    """
    if assent not in (None, "closing", "individual", "binding"):
        raise ValueError("Expected 'closing', 'individual', 'binding' or None for assent")
    size = 3 if assent is None else 4
    orders = set()
    for ranks in product(range(size), repeat=size):
        # Keep one representative per weak order, with no gaps from zero.
        if len(set(ranks)) != max(ranks) + 1:
            continue
        row = ConsultationOrder(*ranks)
        if row.onset >= row.announcement:
            continue
        if completed_before_announcement and row.completion >= row.announcement:
            continue
        if prior_counsel and row.onset >= row.completion:
            continue
        if row.assent is not None:
            after = row.announcement if assent == "closing" else row.onset
            if row.assent <= after:
                continue
        orders.add(row)
    return orders


def maker_forecasts(reason: str, assignment: str | None = None, *,
                    count_parts: bool = False) -> dict[str, frozenset[str]]:
    """Positive predictions only, for one reason and one proposed scope of work.

    A role can be predicted without specifying a product. Counting a part's
    maker among makers of the whole never licenses the converse inference.
    """
    if reason not in ("choice", "mortality"):
        raise ValueError("Expected 'choice' or 'mortality'")
    if assignment not in (None, "part", "whole"):
        raise ValueError("Expected 'part', 'whole' or None")

    prediction = {"role"}
    if assignment is not None:
        prediction.add(assignment)
    if assignment == "part" and count_parts:
        prediction.add("whole")

    grounds = {
        "human": {"choice", "mortality"},
        "irrational animal": {"mortality"},
        "plant": {"mortality"},
    }
    return {kind: frozenset(prediction) if reason in reasons else frozenset()
            for kind, reasons in grounds.items()}


def creation_supports(kind: str, *, exclude: bool = False,
                      forward_requirement: bool = False) -> Basis:
    """Trial grounds for any subordinate role in making one kind (Creation §§72–73).

    By default choice suffices for a role. The forward requirement replaces
    that rule with its converse and admits a direct role grant to test it.
    Either direction allows a separate exclusion from explicit incapacity.
    The strong §72 grant bears only on the animal. Mortality is inert here.
    """
    if kind not in ("human", "irrational animal", "plant"):
        raise ValueError(f"Unknown creation kind: {kind!r}")
    grants = {"choice", "!choice", "mortality", "animal_alone"}
    if forward_requirement:
        grants.add("role")
        rules = {"requirement": Rule(("role",), "choice",
                                     "Delegation requires capacity for culpable choice.")}
    else:
        rules = {"choice": Rule(("choice",), "role",
                                "Culpable choice warrants dividing the work.")}
    if exclude:
        rules["exclusion"] = Rule(("!choice",), "!role",
                                  "Incapacity for culpable choice excludes delegation.")
    if kind == "irrational animal":
        rules["reservation"] = Rule(("animal_alone",), "!role",
                                    "God alone makes the animal, including its parts.")
    return supports(grants, rules)


class Contribution(NamedTuple):
    """One positive attribution within a passage. The actor may be a group."""
    actor: str
    occasion: str
    component: str
    whole: str


def contributions() -> dict[str, set[Contribution]]:
    """Separate local assignments. No exclusivity or other roles are implied."""
    flight = readings()["Flight 68–72"].relations["makes"]
    return {
        "Flight 68–72": {
            Contribution(actor, "formation", part, "composite human")
            for actor, part in flight
        },
        "Proclus via Domaradzki": {
            Contribution("Demiurge", "reported formation", "rational soul", "living being"),
            Contribution("Demiurge", "reported formation", "first vehicle", "living being"),
            Contribution("young gods", "reported formation", "perishable constituents",
                         "living being"),
        },
    }


@dataclass(frozen=True)
class FlightReport:
    """True records a clause of §§68–72. False withholds it without denial."""

    rows: frozenset[Contribution]
    article: bool
    composite_plural: bool
    intellect_singleton: bool

    def trial_maker_count(self, grouping: dict[str, str]) -> int:
        """Count occupied classes of recorded contributors to the composite.

        Supply a nonblank label for each contributor. Unused labels do not
        count. Even a single occupied class leaves exclusivity undecided.
        """
        classes = set()
        for row in self.rows:
            if (row.occasion, row.whole) != ("formation", "composite human"):
                continue
            label = grouping.get(row.actor)
            if not isinstance(label, str) or not label.strip():
                raise ValueError(f"Supply a maker class for {row.actor}")
            classes.add(label)
        return len(classes)

    def component_assignments(
        self, *, exclusive: bool = False, transfer: bool = False,
        rational_subset_intellect: bool = False, intellect_subset_rational: bool = False,
    ) -> set[tuple[frozenset[str], frozenset[str]]]:
        """Complete (rational part, pure intellect) maker sets ignoring all three clauses.

        Fix God in both sets and allow only the powers as an additional party.
        Exclusive reserves the rational part to God. Each subset condition
        carries membership from the first named set to the second.
        Transfer retains the original equality trial by requiring both.
        """
        required = {row.actor for row in self.rows
                    if row[1:] == ("formation", "rational part", "composite human")}
        alone = frozenset({"God"})
        options = (alone, alone | {"powers"})
        return {(rational, intellect) for rational, intellect in product(options, repeat=2)
                if required <= rational
                and (not exclusive or rational == alone)
                and (not (transfer or rational_subset_intellect) or rational <= intellect)
                and (not (transfer or intellect_subset_rational) or intellect <= rational)}


def flight_report() -> FlightReport:
    """Keep the reported counts separate from the two component attributions."""
    return FlightReport(frozenset(contributions()["Flight 68–72"]),
                        article=True, composite_plural=True, intellect_singleton=True)


def component_images(source: set[Contribution], target: set[Contribution],
                     names: dict[str, str]) -> dict[str, set[str]]:
    """Admissible images per component, including empty sets for failed matches.

    Use distinct labels across sorts as in contributions(). Fix every source
    actor, occasion and whole in names. Component names are optional. A total
    map chooses one image per component, allowing different parts to coincide.
    """
    products: dict[tuple[str, str, str], set[str]] = {}
    for actor, occasion, part, whole in target:
        products.setdefault((actor, occasion, whole), set()).add(part)

    images: dict[str, set[str]] = {}
    for actor, occasion, part, whole in source:
        key = names[actor], names[occasion], names[whole]
        choices = products.get(key, set())
        if part not in images:
            images[part] = {names[part]} if part in names else choices.copy()
        images[part].intersection_update(choices)
    return images


def contribution_projections(rows: set[Contribution]) -> tuple[
        set[tuple[str, str, str]], set[tuple[str, str, str]]]:
    """List actors and components separately by occasion and whole in one reading."""
    return ({(r.actor, r.occasion, r.whole) for r in rows},
            {(r.component, r.occasion, r.whole) for r in rows})


def contribution_additions(rows: set[Contribution]) -> set[Contribution]:
    """Return pairings allowed by one reading's lists but absent from its record.

    These are candidates for comparison only. The join supplies no evidence
    that anyone made an additional contribution.
    """
    actors, components = contribution_projections(rows)
    joined = compatible([
        (dict(actor=a, occasion=o, whole=w) for a, o, w in actors),
        (dict(component=p, occasion=o, whole=w) for p, o, w in components),
    ])
    return {Contribution(**dict(entry)) for entry in joined} - rows


def assess_need(scene: Model) -> dict[tuple, str]:
    """Inspect the proposed consequent only where delegation is attested."""
    facts = scene.relations
    outcomes = {
        (False, False): "unsettled",
        (True, False): "confirmed",
        (False, True): "counterexample",
        (True, True): "conflict",
    }
    return {
        task: outcomes[task in facts["needs"], task in facts["denies_need"]]
        for task in facts["delegates"]
    }


class HelperComparison(NamedTuple):
    recruitment: bool
    inability: bool
    recruitment_opposed: bool
    inability_opposed: bool


def compare_external_help(source: Model, target: Model, assignment: tuple[str, str, str],
                          mapping: dict[str, str], *,
                          images: set[tuple[str, str]] | frozenset[tuple[str, str]] = frozenset(),
                          require_image: bool = False, as_recruitment: bool = False,
                          infer_need: bool = False) -> HelperComparison | None:
    """Compare two editorial predictions with independent target signs.

    Return None without a delegation or a complete translation. For one
    occasion, images lists source (recipient, task) pairs. Only recruitment
    within the chosen scope is exported. False supplies no signed denial.
    """
    if assignment not in source.relations["delegates"] or not all(x in mapping for x in assignment):
        return None

    # Distinct recipients or tasks may have the same translation.
    recruitment = as_recruitment and (not require_image or assignment[1:] in images)
    inability = recruitment and infer_need
    row = tuple(mapping[x] for x in assignment)
    return HelperComparison(recruitment, inability,
                            recruitment and row in target.relations["rejects_help"],
                            inability and row in target.relations["denies_need"])


# Confusion §171 speaks generally. Only §§180–182 supply the occasion
# for the execution and its purpose.
CORRECTION_BASELINE = frozenset({
    "correction_can_help", "others_execute", "preserve_divine_goodness",
})


def correction_supports() -> Basis:
    """Editorial trials for the benefit of the Babel penalty to the builders.

    The purpose explains the choice of executors. It supplies no permission
    to credit God with a particular good outcome.
    """
    inputs = CORRECTION_BASELINE | {
        "apply_to_babel", "actual_benefit", "credit_good_to_god",
        "executor_only_credit", "delegation_excludes_benefit",
    }
    return supports(inputs, {
        "scope": Rule(("correction_can_help", "apply_to_babel"), "possible_benefit",
                      "The possibility of correction extends to this penalty."),
        "actuality": Rule(("actual_benefit",), "possible_benefit",
                          "What benefited the builders could benefit them."),
        "credit": Rule(("actual_benefit", "credit_good_to_god"), "divine_credit",
                       "Credit God with the good achieved through correction."),
        "exclusive": Rule(("others_execute", "executor_only_credit"), "!divine_credit",
                          "Only those who inflict the penalty can receive credit."),
        "exclude": Rule(("others_execute", "delegation_excludes_benefit"), "!actual_benefit",
                        "A penalty inflicted by others does no good to the builders."),
    })


def correction_responses(additions: set[str] | frozenset[str]) -> tuple[
        frozenset[str], frozenset[str]]:
    """Signed answers before and after withholding the builders' improvement."""
    questions = ("possible_benefit", "actual_benefit", "divine_credit")
    return _responses(correction_supports(), questions, CORRECTION_BASELINE | additions,
                      "actual_benefit")


def julian_supports() -> Basis:
    """Trial for Against the Galilaeans I, Wright pp. 353–359.

    L grants the division of speech. A permits attributing it to the
    companions and T permits extending their responsibility to character.
    Direct C and D test independent grounds for attribution and diversity.
    Neither licenses a judgment of moral deterioration (M).
    """
    return supports(set("LATCD"), {
        "speech": Rule(("L", "A"), "R", "The companions are responsible for dividing speech."),
        "transfer": Rule(("R", "T"), "C",
                         "The companions are responsible for differences of character."),
        "diversity": Rule(("C",), "D", "Characters differ."),
    })


def julian_responses(permanent: set[str] | frozenset[str]) -> tuple[
        frozenset[str], frozenset[str]]:
    """Signed answers during the concession of L and on restoring permanent grants."""
    return _responses(julian_supports(), ("R", "C", "D", "M"), permanent | {"L"},
                      None if "L" in permanent else "L")


def babel_reports() -> dict[str, set[str]]:
    """Julian's argument and the targets inferred from Cyril's objections in IV.15."""
    return {
        "Julian": {"resemblance", "character_difference"},
        "target": {"equal_honour", "moral_corruption"},
    }


def babel_report_supports() -> Basis:
    """Compare each report separately with fixed editorial permissions.

    For corroboration, apply the same basis to the rows available from
    each source alone. A permission supplies no report on its own.
    """
    inputs = {"identify_rank", "identify_character"}.union(*babel_reports().values())
    return supports(inputs, {
        "likeness": Rule(("resemblance",), "rank", "Compare the companions with God."),
        "peers": Rule(("equal_honour",), "rank", "Peers have the same standing."),
        "difference": Rule(("character_difference",), "character",
                           "Character can vary among peoples."),
        "corruption": Rule(("moral_corruption",), "character",
                           "Moral decline concerns character."),
        "rank_match": Rule(("resemblance", "identify_rank"), "equal_honour",
                           "Read resemblance as equality of honour."),
        "character_match": Rule(("character_difference", "identify_character"),
                                "moral_corruption", "Read difference as deterioration."),
    })


SourceRow = tuple[str, str]  # (source, original report row)
BabelPair = tuple[frozenset[SourceRow], frozenset[SourceRow]]


class BabelComparison(NamedTuple):
    matches: frozenset[str]
    suppliers: dict[str, set[str]]
    provenance: dict[str, set[str]]
    witnesses: dict[str, set[str]]

    @property
    def covers(self) -> dict[str, frozenset[frozenset[str]]]:
        """Inclusion-minimal source sets carrying each report's original rows."""
        return {voice: _supplier_covers(rows, self.provenance)
                for voice, rows in babel_reports().items()}

    @property
    def disjoint_pairs(self) -> frozenset[tuple[frozenset[str], frozenset[str]]]:
        """All minimal (Julian, target) covers with no source in common."""
        covers = self.covers
        return frozenset((left, right)
                         for left, right in product(covers["Julian"], covers["target"])
                         if left.isdisjoint(right))

    def origin_disjoint_pairs(self, origins: dict[SourceRow, str]) -> frozenset[BabelPair]:
        """Choose one source per original row, with no origin shared across reports.

        Supply one origin label for every attested (source, row). Only the
        selected lines count. The same source can transmit distinct origins.
        """
        lines = {row: {(source, row) for source in sources}
                 for row, sources in self.provenance.items()}
        if origins.keys() != set().union(*lines.values()):
            raise ValueError("Expected origins for exactly the attested Babel source rows")

        def choices(rows):
            for selection in product(*(lines[row] for row in rows)):
                yield frozenset(selection), {origins[line] for line in selection}

        reports = babel_reports()
        return frozenset(
            (left, right)
            for (left, a), (right, b) in product(choices(reports["Julian"]),
                                                choices(reports["target"]))
            if a.isdisjoint(b))

    def fixed_origin_pairs(self, genealogies: dict[str, dict[SourceRow, str]]) -> tuple[
            frozenset[BabelPair], tuple[str, ...]]:
        """Return all fixed pairs and, on failure, one inclusion-minimal conflict.

        Origin labels are local to each genealogy. Every pair assigns all four
        rows, so the natural join is intersection on the selected source rows.
        """
        if not genealogies:
            raise ValueError("Expected at least one Babel genealogy")
        choices = {name: self.origin_disjoint_pairs(origins)
                   for name, origins in genealogies.items()}
        fixed = frozenset.intersection(*choices.values())
        if fixed:
            return fixed, ()

        # Removing constraints can only enlarge the intersection, so a name
        # needed now will still be needed after any later deletions.
        for name in tuple(choices):
            if len(choices) == 1:
                break
            others = (pairs for key, pairs in choices.items() if key != name)
            if not frozenset.intersection(*others):
                del choices[name]
        return fixed, tuple(choices)


def compare_babel_sources(sources: dict[str, set[str]], permissions: set[str]) -> BabelComparison:
    """Compare the two fixed reports, then test each named source alone.

    Suppliers can use the editorial permissions, even for an unmatched
    claim. Witnesses must carry every original row of a report directly.
    """
    reports = babel_reports()
    basis = babel_report_supports()
    rows = set().union(*reports.values())
    if not permissions <= basis.vocabulary - rows:
        raise ValueError("Expected Babel identification permissions")
    if any(not given <= rows for given in sources.values()):
        raise ValueError("Sources must contain only original Babel report rows")

    claims = tuple(reports["target"])

    def answers(given):
        return _responses(basis, claims, given | permissions, None)[0]

    matches = answers(reports["Julian"]) & answers(reports["target"])
    derived = {s: answers(given) for s, given in sources.items()}
    suppliers = {q: {s for s in derived if q in derived[s]} for q in claims}
    provenance = {row: {s for s in sources if row in sources[s]} for row in rows}
    witnesses = {voice: set.intersection(*(provenance[row] for row in report))
                 for voice, report in reports.items()}
    return BabelComparison(matches, suppliers, provenance, witnesses)


def babel_supports() -> Basis:
    """Editorial trials for Against Julian IV.15, with sufficiency borrowed from I.33."""
    inputs = {"trinitarian", "hinders_building", "equal_honour", "exhaustive_address",
              "sufficient", "executors_addressed", "executors_needed", "addressees_execute"}
    # The converse (addressees execute) supplies no exclusion of other actors.
    return supports(inputs, {
        "address": Rule(("trinitarian",), "internal_address",
                        "The Trinity addresses itself."),
        "rank": Rule(("internal_address", "equal_honour"), "rank_rebuttal",
                     "Internal address answers the proposed inference to peers."),
        "effect": Rule(("hinders_building",), "moral_gap",
                       "The work can stop without a change of character."),
        "scope": Rule(("internal_address", "exhaustive_address"), "no_outside_address",
                      "The internal reading accounts for every addressee."),
        "address_limit": Rule(("no_outside_address", "executors_addressed"),
                              "no_outside_execution", "Only addressees can act."),
        "need_limit": Rule(("sufficient", "executors_needed"), "no_outside_execution",
                           "An outsider could act only if indispensable."),
    })
