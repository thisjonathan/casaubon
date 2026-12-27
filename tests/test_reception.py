"""Independent truth conditions for the command-and-touch experiment."""
from inspect import signature
from itertools import combinations, product
import json
from tempfile import TemporaryDirectory
from pathlib import Path
from zipfile import ZipFile
import unittest
from unittest.mock import patch

from casaubon import reception as r
from casaubon.corpus import DOCS
from scripts import package


def subsets(items):
    return (frozenset(xs) for size in range(len(items) + 1) for xs in combinations(items, size))


def expected(keys, choices, *, trial=False):
    # Evaluate the proposed readings directly, without a rule engine.
    identity = {"iron", "same"} <= keys and (not trial or "iron-identifies-power" in choices)
    possessive = {"coworker", "division"} <= keys and "essential-is-divine" in choices
    divine = "divine" in keys or identity or possessive
    yes = {
        "life-by-touch": divine or bool(keys & {"coworker", "iron", "flesh"}),
        "divine-both": divine,
        "human-activity": bool(keys & {"division", "human"}),
        "shows-union": "union" in keys,
        "union-referent": "union" in keys and "lesson-as-referent" in choices,
        "divine-referent": "divine" in keys or (divine and "power-as-referent" in choices),
    }
    if trial:
        yes["flesh-essential"] = ({"coworker", "division"} <= keys
                                  and "essential-is-human" in choices)
    result = {q: "supported" if holds else "open" for q, holds in yes.items()}
    if "restriction" in keys and "broad-exclusion" in choices:
        result["divine-referent"] = "both" if yes["divine-referent"] else "opposed"
    return result


class ReceptionTests(unittest.TestCase):
    def test_joint_exceptions_against_direct_readings(self):
        self.assertIn("joint", signature(r.local_exceptions).parameters)
        records = r.acts()
        q = "divine-referent"
        broad, lesson = "broad-exclusion", "lesson-as-referent"
        given = frozenset(r.BRIDGES)
        choices = list(subsets(given))
        good = {}
        for act, record in records.items():
            keys = {c["key"] for c in record["clauses"]}
            good[act] = {s for s in choices if expected(keys, s)[q] == "supported"}
            self.assertEqual(good[act], {s for s in choices
                                        if r.read(act, bridges=s)[q] == "supported"})

        def coupled(row):
            a, b = row["op7"], row["op8"]
            return lesson not in a or lesson not in b or broad in a or broad in b

        def rows():
            for values in product(choices, repeat=len(records)):
                yield dict(zip(records, values))

        total = successful = 0
        cuts = set()
        for row in rows():
            total += 1
            if all(s in good[a] for a, s in row.items()):
                successful += 1
                if coupled(row):
                    cuts.add(frozenset((a, b) for a, s in row.items() for b in given - s))
        self.assertEqual((total, successful, len(cuts)), (65536, 2048, 1536))
        self.assertTrue(hasattr(r, "_joint_withdrawals"))
        actual = r._joint_withdrawals(filter(coupled, rows()), given, None, q, "!" + q, False)
        self.assertEqual(set(actual), cuts)
        minima = {cut for cut in cuts if not any(other < cut for other in cuts)}
        base = frozenset({("op7", broad), ("op8", broad)})
        self.assertEqual(minima, {base | {(a, lesson)} for a in ("op7", "op8")})
        self.assertEqual(r.local_exceptions(q, given=given, joint=filter(coupled, rows())), minima)
        self.assertEqual(r.local_exceptions(q, given=given), {base})
        for a in ("op7", "op8"):
            result = r.read(a, bridges=given - {broad, lesson})
            self.assertEqual((result["shows-union"], result["union-referent"]),
                             ("supported", "open"))
        study = Path(__file__).resolve().parents[1] / "docs/history/command-and-touch.md"
        self.assertIn("local_exceptions(q, given=given, joint=", study.read_text(encoding="utf-8"))

    def test_joint_exceptions_validate_and_intersect_policies(self):
        self.assertIn("joint", signature(r.local_exceptions).parameters)
        q = "life-by-touch"
        empty = dict.fromkeys(r.acts(), frozenset())
        for bad in ({"op7": set()}, {**empty, "extra": set()}, list(empty),
                    {**empty, "op9": {"iron-identifies-power"}}, {**empty, "op9": None}):
            with self.assertRaises(ValueError):
                r.local_exceptions(q, given=(), joint=[empty, bad])
        with self.assertRaises(ValueError):
            r.local_exceptions("unknown", given=(), joint=[])
        with self.assertRaises(ValueError):
            r.local_exceptions("divine-referent", given=(), trial=True,
                               joint=[{**empty, "op9": {"essential-is-divine", "essential-is-human"}}])
        self.assertEqual(r.local_exceptions(q, given=(), joint=[]), set())
        self.assertEqual(r.local_exceptions(q, given=(), joint=[empty]), {frozenset()})
        broad = "broad-exclusion"
        row = {**empty, "op7": {broad}}
        self.assertEqual(r.local_exceptions(q, given=(), joint=[row]), set())
        self.assertEqual(r.local_exceptions(q, given={broad}, admissible=[set()],
                                            joint=[empty, row]),
                         {frozenset((a, broad) for a in empty)})
        # Two incomparable repairs of different sizes, even for a signed denial.
        early = {a: record for a, record in r.acts().items() if a in ("op7", "op8")}
        given = frozenset(r.BRIDGES)
        power, lesson = "power-as-referent", "lesson-as-referent"
        with patch.object(r, "acts", return_value=early):
            rows = [{"op7": iter(given - {power}), "op8": given - {power}},
                    {"op7": given - {"essential-is-divine"}, "op8": given - {power, lesson}}]
            self.assertEqual(r.local_exceptions("!divine-referent", given=given, joint=rows),
                             {frozenset({("op7", power), ("op8", power)}),
                              frozenset({("op7", "essential-is-divine"), ("op8", power),
                                         ("op8", lesson)})})

    def test_local_exceptions_under_editorial_dependencies(self):
        self.assertIn("admissible", signature(r.local_exceptions).parameters)
        q = "divine-referent"
        broad = "broad-exclusion"
        lesson = "lesson-as-referent"
        given = frozenset(r.BRIDGES)

        def policy(permission):
            return (s for s in subsets(given) if permission not in s or broad in s)

        self.assertEqual(r.local_exceptions(q, given=given),
                         {frozenset({("op7", broad), ("op8", broad)})})
        self.assertEqual(r.local_exceptions(q, given=given, admissible=policy("power-as-referent")),
                         set())
        self.assertEqual(r.local_exceptions(q, given=given, admissible=policy(lesson)),
                         {frozenset({("op7", broad), ("op8", broad),
                                     ("op7", lesson), ("op8", lesson)})})
        study = Path(__file__).resolve().parents[1] / "docs/history/command-and-touch.md"
        self.assertIn("local_exceptions(q, given=given, admissible=", study.read_text(encoding="utf-8"))

    def test_local_exceptions_validate_the_whole_family(self):
        self.assertIn("admissible", signature(r.local_exceptions).parameters)
        with self.assertRaises(ValueError):
            r.local_exceptions("unknown", given=(), admissible=[])
        for trial, invalid in ((False, {"iron-identifies-power"}),
                               (True, {"essential-is-divine", "essential-is-human"})):
            with self.assertRaises(ValueError):
                r.local_exceptions("divine-referent", given=(), trial=trial,
                                   admissible=[set(), invalid])
        self.assertEqual(r.local_exceptions("life-by-touch", given=(), admissible=[set()]),
                         {frozenset()})

    def test_admissible_local_exceptions_against_direct_readings(self):
        self.assertIn("admissible", signature(r.local_exceptions).parameters)
        records = r.acts()
        early = {a: records[a] for a in ("op7", "op8")}
        for trial, vocabulary in ((False, r.BRIDGES), (True, r.TRIAL_BRIDGES)):
            choices = [s for s in subsets(vocabulary)
                       if not {"essential-is-divine", "essential-is-human"} <= s]
            tables = {a: {s: expected({c["key"] for c in row["clauses"]}, s, trial=trial)
                          for s in choices} for a, row in records.items()}
            restricted = [s for s in choices if len(s) in (1, 3)]
            starts = [frozenset(vocabulary) - {reading}
                      for reading in ("essential-is-human", "essential-is-divine")]
            questions = tables["op7"][frozenset()]
            for acts in (records, early):
                with patch.object(r, "acts", return_value=acts):
                    cases = product(starts, (choices, restricted, []), questions,
                                    (("", "supported"), ("!", "opposed")))
                    for given, family, q, (prefix, verdict) in cases:
                        maxima = {}
                        for a in acts:
                            good = {s for s in family if s <= given and tables[a][s][q] == verdict}
                            maxima[a] = [s for s in good if not any(s < t for t in good)]
                        repairs = {frozenset((a, b) for a, keep in zip(acts, kept)
                                             for b in given - keep)
                                   for kept in product(*maxima.values())}
                        actual = r.local_exceptions(prefix + q, given=given, trial=trial,
                                                    admissible=map(iter, family))
                        self.assertEqual(actual, repairs, (trial, prefix + q, given, len(family)))

    def test_local_exceptions_keep_both_restrictions(self):
        self.assertTrue(hasattr(r, "local_exceptions"))
        q = "divine-referent"
        broad = "broad-exclusion"
        given = {"essential-is-divine", "power-as-referent", broad}
        self.assertEqual(r.local_exceptions(q, given=iter(given)),
                         {frozenset({("op7", broad), ("op8", broad)})})
        for here, other in (("op7", "op8"), ("op8", "op7")):
            self.assertEqual(r.read(here, bridges=given - {broad})[q], "supported")
            self.assertEqual(r.read(other, bridges=given)[q], "both")
            self.assertEqual(r.read(here, bridges=given, omit={"restriction"})[q],
                             "supported")
            self.assertTrue(r.grounds(here, "!" + q))
            self.assertFalse(r.grounds(here, "!" + q, omit={"restriction"}))
        self.assertEqual(r.local_exceptions("divine-both", given=given), {frozenset()})
        self.assertEqual(r.local_exceptions(q, given=given - {"essential-is-divine"}), set())
        self.assertEqual(r.local_exceptions(q, given=given, trial=True), set())
        study = Path(__file__).resolve().parents[1] / "docs/history/command-and-touch.md"
        self.assertIn("local_exceptions(", study.read_text(encoding="utf-8"))

    def test_local_exceptions_validate_before_withholding(self):
        self.assertTrue(hasattr(r, "local_exceptions"))
        with self.assertRaises(ValueError):
            r.local_exceptions("unknown", given=())
        with self.assertRaises(ValueError):
            r.local_exceptions("life-by-touch", given={"iron-identifies-power"})
        with self.assertRaises(ValueError):
            r.local_exceptions("life-by-touch", trial=True,
                               given={"essential-is-human", "essential-is-divine"})

    def test_local_exceptions_for_a_denial_have_alternative_cuts(self):
        self.assertTrue(hasattr(r, "local_exceptions"))
        early = {a: row for a, row in r.acts().items() if a in ("op7", "op8")}
        power = "power-as-referent"
        essential = "essential-is-divine"
        given = {power, essential, "broad-exclusion"}
        with patch.object(r, "acts", return_value=early):
            self.assertEqual(r.local_exceptions("!divine-referent", given=given),
                             {frozenset({("op8", power), ("op7", b)})
                              for b in (power, essential)})

    def test_local_exceptions_against_maximal_retained_choices(self):
        self.assertTrue(hasattr(r, "local_exceptions"))
        for trial, vocabulary, count in ((False, r.BRIDGES, 16), (True, r.TRIAL_BRIDGES, 48)):
            choices = [s for s in subsets(vocabulary)
                       if not {"essential-is-divine", "essential-is-human"} <= s]
            self.assertEqual(len(choices), count)
            rows = {a: {s: r.read(a, bridges=s, trial=trial) for s in choices}
                    for a in r.acts()}
            for q in rows["op8"][frozenset()]:
                for sign, verdict in ((q, "supported"), ("!" + q, "opposed")):
                    for given in choices:
                        maxima = {}
                        for act, table in rows.items():
                            good = [s for s in choices if s <= given and table[s][q] == verdict]
                            maxima[act] = [s for s in good if not any(s < t for t in good)]
                        repairs = {frozenset((a, b) for a, keep in zip(rows, kept)
                                             for b in given - keep)
                                   for kept in product(*maxima.values())}
                        self.assertEqual(r.local_exceptions(sign, given=given, trial=trial),
                                         repairs, (trial, sign, given))

    def test_unopposed_reference(self):
        self.assertTrue(hasattr(r, "unopposed_bridges"))
        question = "divine-referent"
        broad = {"broad-exclusion"}
        for trial in (False, True):
            route = frozenset({"essential-is-divine", "power-as-referent"})
            if trial:
                route |= {"iron-identifies-power"}
            self.assertEqual(r.common_bridges(question, trial=trial, given=broad), {route})
            self.assertEqual([r.read(a, trial=trial, bridges=route | broad)[question]
                              for a in r.acts()], ["both", "both", "supported", "supported"])
            self.assertEqual(r.unopposed_bridges(question, trial=trial), {route})
            self.assertEqual(r.unopposed_bridges(question, trial=trial, given=broad), set())
            self.assertEqual(r.unopposed_bridges(question, trial=trial, given=route),
                             {frozenset()})
        study = Path(__file__).resolve().parents[1] / "docs/history/command-and-touch.md"
        self.assertIn("unopposed_bridges(", study.read_text(encoding="utf-8"))

    def test_unopposed_assignments_against_local_readings(self):
        self.assertTrue(hasattr(r, "unopposed_bridges"))
        for trial, vocabulary, count in ((False, r.BRIDGES, 16), (True, r.TRIAL_BRIDGES, 48)):
            choices = [s for s in subsets(vocabulary)
                       if not {"essential-is-divine", "essential-is-human"} <= s]
            self.assertEqual(len(choices), count)
            rows = {s: [r.read(a, bridges=s, trial=trial) for a in r.acts()] for s in choices}
            for question in rows[frozenset()][0]:
                for sign, verdict in ((question, "supported"), ("!" + question, "opposed")):
                    working = {s for s, answers in rows.items()
                               if all(row[question] == verdict for row in answers)}
                    for given in choices:
                        additions = {s - given for s in working if given <= s}
                        minima = {s for s in additions if not any(t < s for t in additions)}
                        self.assertEqual(r.unopposed_bridges(sign, given=given, trial=trial,
                                                             admissible=iter(choices)),
                                         minima, (trial, sign, given))

    def test_unopposed_restricted_families(self):
        self.assertTrue(hasattr(r, "unopposed_bridges"))
        reference = "divine-referent"
        power = "power-as-referent"
        essential = frozenset({"essential-is-divine"})
        minimum = essential | {power}
        larger = minimum | {"lesson-as-referent"}
        restricted = [s for s in subsets(r.BRIDGES) if s != minimum]
        self.assertEqual(r.unopposed_bridges(reference, admissible=restricted), {larger})
        self.assertEqual(r.unopposed_bridges(reference, given=minimum, admissible=restricted),
                         {frozenset({"lesson-as-referent"})})
        dependent = [s for s in subsets(r.BRIDGES) if power not in s or "broad-exclusion" in s]
        self.assertEqual(r.unopposed_bridges(reference, admissible=dependent), set())
        self.assertEqual(r.unopposed_bridges("divine-both", admissible=dependent), {essential})
        alternatives = [essential, {power, "broad-exclusion"}, minimum]
        self.assertEqual(r.unopposed_bridges("life-by-touch", admissible=alternatives),
                         {essential, frozenset({power, "broad-exclusion"})})
        self.assertEqual(r.unopposed_bridges("life-by-touch", admissible=[]), set())
        self.assertEqual(r.unopposed_bridges("life-by-touch", given=essential,
                                             admissible=[set()]), set())
        with self.assertRaises(ValueError):
            r.unopposed_bridges("unknown", admissible=[])
        with self.assertRaises(ValueError):
            r.unopposed_bridges(reference, admissible=[{"iron-identifies-power"}])
        with self.assertRaises(ValueError):
            r.unopposed_bridges(reference, trial=True,
                                 admissible=[essential | {"essential-is-human"}])

    def test_unopposed_denial_in_the_early_works(self):
        self.assertTrue(hasattr(r, "unopposed_bridges"))
        early = {key: row for key, row in r.acts().items() if key in ("op8", "op7")}
        with patch.object(r, "acts", return_value=early):
            denial = "!divine-referent"
            self.assertEqual(r.unopposed_bridges(denial), {frozenset({"broad-exclusion"})})
            # Only Op. 8 now has a positive proof. A single objection suffices.
            self.assertEqual(r.unopposed_bridges(denial, given={"power-as-referent"}), set())

    def test_disputed_early_readings(self):
        self.assertTrue(hasattr(r, "TRIAL_BRIDGES"))
        link = "iron-identifies-power"
        human = "essential-is-human"
        divine = "essential-is-divine"
        self.assertEqual(set(r.TRIAL_BRIDGES), set(r.BRIDGES) | {link, human})
        self.assertEqual(r.read("op8", trial=True)["divine-both"], "open")
        self.assertEqual(r.read("op8", trial=True)["life-by-touch"], "supported")
        self.assertEqual(r.grounds("op8", "divine-both", trial=True),
                         {r.Grounds(frozenset({"same", "iron"}), frozenset({link}))})
        silent = r.read("op7", trial=True)
        rival = r.read("op7", trial=True, bridges={human})
        self.assertEqual(silent["flesh-essential"], "open")
        self.assertEqual(rival, {**silent, "flesh-essential": "supported"})
        self.assertEqual(rival["divine-both"], "open")
        self.assertEqual(r.common_bridges("divine-both", trial=True),
                         {frozenset({link, divine})})
        self.assertFalse(r.common_bridges("divine-both", trial=True, given={human}))
        gloss = {"power-as-referent", "broad-exclusion"}
        self.assertEqual(r.read("op8", trial=True, bridges=gloss)["divine-referent"], "opposed")
        self.assertEqual(r.read("op8", trial=True, bridges=gloss | {link})["divine-referent"],
                         "both")
        with self.assertRaises(ValueError):
            r.read("op7", trial=True, bridges={human, divine})
        with self.assertRaises(ValueError):
            r.read("op8", bridges={link})
        study = (Path(__file__).resolve().parents[1] / "docs/history/command-and-touch.md")
        for term in (link, human, "οὐσιώδους αὐτοῦ ἐνεργείας", "trial=True"):
            self.assertIn(term, study.read_text(encoding="utf-8"))

    def test_trial_signed_supports_and_completions(self):
        self.assertTrue(hasattr(r, "TRIAL_BRIDGES"))
        choices = [s for s in subsets(r.TRIAL_BRIDGES)
                   if not {"essential-is-divine", "essential-is-human"} <= s]
        self.assertEqual(len(choices), 48)
        common = {}
        for act, row in r.acts().items():
            keys = {c["key"] for c in row["clauses"]}
            routes = {sign: r.grounds(act, sign, trial=True)
                      for q in expected(keys, set(), trial=True) for sign in (q, "!" + q)}
            proofs = {sign: set() for sign in routes}
            for keep in subsets(keys):
                for selected in choices:
                    answers = expected(keep, selected, trial=True)
                    self.assertEqual(r.read(act, bridges=selected, omit=keys - keep, trial=True),
                                     answers, (act, keep, selected))
                    signs = {sign for q, answer in answers.items()
                             for sign, status in ((q, "supported"), ("!" + q, "opposed"))
                             if answer in (status, "both")}
                    via_grounds = {sign for sign, paths in routes.items()
                                   if any(g.clauses <= keep and g.bridges <= selected
                                          for g in paths)}
                    self.assertEqual(via_grounds, signs, (act, keep, selected))
                    if keep == keys:
                        for sign in signs:
                            proofs[sign].add(selected)
            for sign, successes in proofs.items():
                common.setdefault(sign, set(choices)).intersection_update(successes)
        for sign, successes in common.items():
            for given in choices:
                additions = [s - given for s in successes if given <= s]
                minima = {s for s in additions if not any(t < s for t in additions)}
                self.assertEqual(r.common_bridges(sign, trial=True, given=given), minima,
                                 (sign, given))

    def test_acts_and_sources(self):
        data = json.loads(r.DOSSIER.read_text(encoding="utf-8"))
        self.assertIn("John 6:53", data["source"]["work"])
        self.assertEqual(data["dispute"]["author"], "Hans van Loon")
        acts = r.acts()
        self.assertEqual(list(acts), ["op8", "op7", "pyrrhus", "op9"])
        self.assertTrue(DOCS.keys().isdisjoint(acts))
        for act in acts.values():
            for field in ("reader", "work", "date", "locator", "url", "context",
                          "advanced", "excluded", "inference"):
                self.assertTrue(act[field].strip())
            for clause in act["clauses"]:
                self.assertTrue(clause["location"] and clause["reading"])
                self.assertRegex(clause["greek"], "[α-ω]")
        self.assertEqual(acts["op8"]["clauses"][0]["greek"], "δηλοῦσα τὴν ἕνωσιν")

    def test_every_boundary_and_permission_choice(self):
        for act, row in r.acts().items():
            keys = {c["key"] for c in row["clauses"]}
            for keep in subsets(keys):
                for choices in subsets(r.BRIDGES):
                    self.assertEqual(r.read(act, bridges=choices, omit=keys - keep),
                                     expected(keep, choices), (act, keep, choices))

    def test_common_permissions_without_borrowing_evidence(self):
        # Read all four texts separately under the same editorial conventions.
        for q in r.QUESTIONS:
            working = []
            for choices in subsets(r.BRIDGES):
                if all(expected({c["key"] for c in row["clauses"]}, choices)[q]
                       in ("both", "supported") for row in r.acts().values()):
                    working.append(choices)
            minima = {xs for xs in working if not any(ys < xs for ys in working)}
            self.assertEqual(r.common_bridges(q), minima, q)
        self.assertEqual(r.common_bridges("life-by-touch"), {frozenset()})
        self.assertEqual(r.common_bridges("divine-both"), {frozenset({"essential-is-divine"})})
        self.assertEqual(r.common_bridges("divine-referent"),
                         {frozenset({"essential-is-divine", "power-as-referent"})})
        self.assertFalse(r.common_bridges("shows-union"))

    def test_the_two_objections_are_independent(self):
        bridges = {"broad-exclusion", "power-as-referent"}
        self.assertEqual(r.read("op8", bridges=bridges)["divine-referent"], "both")
        self.assertEqual(r.read("op8", bridges=bridges, omit={"restriction"})["divine-referent"],
                         "supported")
        self.assertEqual(r.read("op8", bridges=bridges, omit={"same"})["divine-referent"],
                         "opposed")
        self.assertEqual(r.read("op8", bridges=bridges)["union-referent"], "open")
        self.assertEqual(r.read("op7", bridges=bridges)["divine-both"], "open")
        self.assertEqual(r.grounds("op8", "!divine-referent"),
                         {r.Grounds(frozenset({"restriction"}), frozenset({"broad-exclusion"}))})
        self.assertEqual(r.grounds("op8", "divine-both"),
                         {r.Grounds(frozenset({"same", "iron"}), frozenset())})

    def test_foreign_clause_and_unrecognized_choices(self):
        with self.assertRaises(ValueError):
            r.read("op7", omit={"iron"})
        with self.assertRaises(ValueError):
            r.read("op9", bridges={"union"})
        with self.assertRaises(ValueError):
            r.common_bridges("divine")

    def test_offline_dossier(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "casaubon.zip"
            package.build(path)
            with ZipFile(path) as archive:
                self.assertEqual(archive.read("Casaubon/sources/_reception/command-and-touch.json"),
                                 r.DOSSIER.read_bytes())
                for name in ("reception", "command-and-touch"):
                    self.assertIn(f"Casaubon/docs/history/{name}.md", archive.namelist())
