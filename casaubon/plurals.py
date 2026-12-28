"""Local readings in docs/history/divine-plurals.md, one model per occasion."""

from .explore import Model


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
