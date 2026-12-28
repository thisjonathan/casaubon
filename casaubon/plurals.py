"""Local readings in docs/history/divine-plurals.md and babel.md."""

from dataclasses import dataclass

from .explore import Model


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


def assess_verse(choice: VerseChoice) -> VerseAssessment | None:
    """Score only the cited reply. Availability cannot fill a missing citation."""
    if choice.cited is None:
        return None
    if choice.cited not in choice.singulars:
        raise ValueError("Cited verse is outside the supplied singulars")
    distance = choice.cited - choice.plural
    reply = choice.singulars[choice.cited]
    same = None if choice.verb is None or reply is None else choice.verb == reply
    return VerseAssessment(distance > 0, abs(distance) <= 2, same)


# Binary rows relate speaker to addressee, principal to adviser, or
# maker to product. Ternary rows keep both parties and the work in view.
_ARITIES = {
    "addresses": 2, "consults": 2, "makes": 2,
    "delegates": 3, "joint": 3, "needs": 3, "denies_need": 3, "rejects_help": 3,
}


def _scene(**facts) -> Model:
    tables = {name: set() for name in _ARITIES}
    tables.update(facts)
    vertices = {v for rows in tables.values() for row in rows for v in row}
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
        "marcellus 2.2.37": _scene(
            addresses={("Father", "Word")},
            joint={("Father", "Word", "human")}),
        "Against Julian I.32–33": _scene(
            addresses={("Trinity", "Trinity")},
            rejects_help={("maker", "other gods", "human")},
            denies_need={("maker", "other gods", "human")}),
    }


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
