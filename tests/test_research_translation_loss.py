"""Rebuild the signed table, then compare every pair within each fixed trial."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import unittest

from casaubon import dialogue
from casaubon.language import parse_phrase


RESEARCH = Path(__file__).resolve().parents[1] / "docs/research"
SYMBOL = {"open": ".", "opposed": "-", "supported": "+", "both": "B"}
CODES = ("+", "-", "B", "+-", "+B", "-B", "+-B")  # OPEN always maps to no


def backwards(grants, questions):
    def proves(sign):
        return sign in grants or any(
            all(proves(p) for p in rule.premises)
            for rule in dialogue.RULES.values() if rule.conclusion == sign
        )

    return {q: ".+-B"[proves(q) + 2 * proves("!" + q)] for q in questions}


def missed(pairs, yes):
    return sum(n for (a, b), n in pairs.items() if (a in yes) == (b in yes))


class TranslationLossTests(unittest.TestCase):
    def setUp(self):
        article = RESEARCH / "translation-loss.md"
        self.assertTrue(article.is_file(), article)
        self.paper = article.read_text(encoding="utf-8")

    def test_every_panel_and_binary_partition(self):
        phrases = [[str(q) for q in parse_phrase(t).readings.values()]
                   for t in dialogue.PHRASES]
        questions = list(dict.fromkeys(q for group in phrases for q in group))
        readings = [pair for group in phrases for pair in combinations(group, 2)]
        docs = dialogue.DOCS
        self.assertEqual((len(docs), len(phrases), sum(map(len, phrases)),
                          len(questions), len(readings)), (22, 7, 16, 13, 11))
        base = {key: backwards(doc.claims, questions) for key, doc in docs.items()}
        for q in questions:
            columns = [", ".join(k for k in docs if base[k][q] == s) or "—"
                       for s in "+-"]
            self.assertIn(f"| `{q}` | {columns[0]} | {columns[1]} |", self.paper)

        # Each denial is a real move. Compare post-move closure with two
        # predictions, backward proof search and a change to one column only.
        for label, targets, expected in (
            ("Shipped", [None], (247, 21, 18, 0)),
            ("Trial", questions, (2964, 520, 216, 18)),
        ):
            counts = Counter()
            pairs = {kind: Counter() for kind in ("Any", "Fixed question", "Same phrase")}
            for target in targets:
                rows = {}
                for key, doc in docs.items():
                    session = dialogue.Session()
                    session.turn(f"use {key}")
                    grants = set(doc.claims)
                    predicted = base[key].copy()
                    if target:
                        session.turn(f"A - {target}")
                        grants.add("!" + target)
                        predicted[target] = {".": "-", "-": "-", "+": "B"}[predicted[target]]
                    books, local = session.context(("A",))
                    self.assertEqual((tuple(books), set(local)),
                                     ((key,), {"!" + target} if target else set()))
                    known = dialogue.close(books, local)
                    row = {q: SYMBOL[dialogue.status(known, q)] for q in questions}
                    self.assertEqual(row, backwards(grants, questions))
                    self.assertEqual(row, predicted)
                    rows[key] = row
                    counts.update(row.values())

                cells = [s for row in rows.values() for s in row.values()]
                groups = {
                    "Any": combinations(cells, 2),
                    "Fixed question": ((rows[a][q], rows[b][q]) for q in questions
                                       for a, b in combinations(docs, 2)),
                    "Same phrase": ((r[a], r[b]) for r in rows.values() for a, b in readings),
                }
                for kind, comparisons in groups.items():
                    pairs[kind].update(tuple(sorted((a, b))) for a, b in comparisons if a != b)

            self.assertEqual(tuple(counts[s] for s in ".-+B"), expected)
            for kind, counter in pairs.items():
                losses = {code: missed(counter, code) for code in CODES}
                best = min(losses.values())
                winners = ", ".join(code for code in CODES if losses[code] == best)
                silence, clash = counter["-", "."], counter["+", "B"]
                self.assertEqual(losses["+B"], silence + clash)
                self.assertIn(f"| {label} | {kind} | {silence} | {clash} | "
                              f"{losses['+']} | {best} | `{winners}` |", self.paper)
                if label == "Trial" and kind == "Fixed question":
                    self.assertEqual([k for k in CODES if not losses[k]], ["+-"])
                    self.assertEqual(losses["+-B"], 332)
                if label == "Shipped" and kind == "Same phrase":
                    self.assertEqual((silence, best), (14, 7))

    def test_common_signed_trials(self):
        self.assertIn("## What changes when A asserts two personal wills?", self.paper)
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        self.assertIn("(translation-loss.md#what-changes-when-a-asserts-two-personal-wills)", index)
        questions = list(dict.fromkeys(
            str(q) for phrase in dialogue.PHRASES for q in parse_phrase(phrase).readings.values()
        ))
        baseline = {key: dialogue.close([key]) for key in dialogue.DOCS}
        self.assertEqual((len(questions), len(baseline)), (13, 22))
        pairs = Counter()
        for op, prefix, expected, additions in (
            ("-", "!", (2964, 520, 216, 18), (265, 0, 0, 0)),
            ("+", "", (2808, 408, 471, 31), (268, 166, 197, 0)),
        ):
            counts = Counter()
            changes = Counter()
            trial_pairs = Counter()
            for target in questions:
                signed = prefix + target
                rows = []
                for key, before in baseline.items():
                    session = dialogue.run([f"use {key}", f"A {op} {target}"], quiet=True)
                    books, local = session.context(("A",))
                    self.assertEqual((tuple(books), set(local)), ((key,), {signed}))
                    known = dialogue.close(books, local)
                    grants = set(dialogue.DOCS[key].claims) | {signed}
                    row = {q: SYMBOL[dialogue.status(known, q)] for q in questions}
                    self.assertEqual(row, backwards(grants, questions))
                    rows.append(row)
                    counts.update(row.values())

                    # Include signs beyond the thirteen questions, once per trial.
                    for claim in known.keys() - before.keys():
                        proof = known[claim]
                        if claim == signed:
                            self.assertFalse(proof.premises)
                            changes["direct"] += 1
                        elif "Excludes" in proof.origin and claim.startswith("!count("):
                            self.assertEqual(proof.premises, (known[signed],))
                            changes["inside" if claim[1:] in questions else "outside"] += 1
                        else:
                            changes["other"] += 1
                trial_pairs.update(tuple(sorted((a[q], b[q]))) for a, b in combinations(rows, 2)
                                   for q in questions if a[q] != b[q])
            pairs.update(trial_pairs)
            self.assertEqual(tuple(counts[s] for s in ".-+B"), expected)
            self.assertEqual(tuple(changes[k] for k in ("direct", "inside", "outside", "other")),
                             additions)
            label = "Assertion" if op == "+" else "Denial"
            self.assertIn(f"| {label} | " + " | ".join(map(str, additions)) + " |", self.paper)
            if op == "+":
                self.assertEqual(trial_pairs, {
                    ("-", "."): 4502, ("+", "."): 3794, ("+", "B"): 391, ("-", "B"): 190,
                })
                positive = [missed(trial_pairs, code) for code in CODES]
                self.assertEqual(positive, [4692, 4185, 8296, 0, 4893, 3984, 581])
                self.assertIn("| Assertions alone | " + " | ".join(map(str, positive)) + " |",
                              self.paper)
        losses = [missed(pairs, code) for code in CODES]
        self.assertEqual(losses, [9716, 8169, 16972, 0, 9585, 8300, 913])
        self.assertIn("| Lost pairs | " + " | ".join(map(str, losses)) + " |", self.paper)

    def test_two_personal_wills(self):
        one, two = "count(personalwills,one)", "count(personalwills,two)"
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        self.assertIn("one personal will OPPOSED at `681` and BOTH at `2014`", index)
        self.assertIn("| One | OPEN | SUPPORTED | OPPOSED | BOTH |\n"
                      "| Two | OPEN | OPPOSED | SUPPORTED | BOTH |", self.paper)
        for key, before, after in (
            ("681", ("open", "open"), ("opposed", "supported")),
            ("2014", ("supported", "opposed"), ("both", "both")),
        ):
            moves = [f"use {key}", f"A ? {one}", f"A ? {two}", f"A + {two}",
                     f"A ? {one}", f"A ? {two}"]
            self.assertIn("\n".join(moves), self.paper)
            samples = dialogue.run(moves, quiet=True).samples
            self.assertEqual(len(samples), 5 if key == "681" else 7)
            self.assertEqual(tuple(s[3] for s in samples[:2]), before)
            self.assertEqual(samples[2][:4], ((key,), (), two, before[1]))
            if key == "2014":
                # The final queries repeat these verdicts on different lines.
                self.assertEqual(samples[3:5], [
                    ((key,), (two,), one, "both", "session line 4, A"),
                    ((key,), (two,), two, "both", "session line 4, A"),
                ])
            for q, verdict, sample in zip((one, two), after, samples[-2:], strict=True):
                self.assertEqual(sample[:4], ((key,), (two,), q, verdict))
                reduced = [moves[0], moves[3], f"A ? {q}"]
                self.assertEqual(dialogue.run(reduced, quiet=True).samples[-1][:4], sample[:4])

    def test_one_denial_per_document_with_different_targets(self):
        human = "suffered(word,human)"
        answers = []
        rows = []
        for key, target, before, after in (
            ("Leo28", "fusion", "supported", "supported"),
            ("681", "fusion", "open", "open"),
            ("Nestorius", human, "open", "opposed"),
            ("Gregory101", human, "supported", "both"),
        ):
            moves = [f"use {key}", f"A - {target}", f"A ? {human}"]
            session = dialogue.run(moves, quiet=True)
            self.assertEqual(dialogue.status(dialogue.close([key]), human), before)
            self.assertEqual(session.samples[-1][:4], ((key,), ("!" + target,), human, after))
            grants = set(dialogue.DOCS[key].claims) | {"!" + target}
            self.assertEqual(backwards(grants, [human])[human], SYMBOL[after])
            answers.append(SYMBOL[after])
            rows.append(f"| `{moves[0]}` | `{moves[1]}` | `{moves[2]}` | "
                        f"{before.upper()} | {after.upper()} |")

        pairs = Counter(combinations(answers, 2))
        self.assertEqual(len(set(answers)), 4)
        self.assertEqual(sum(pairs.values()), 6)
        self.assertEqual(sorted(missed(pairs, code) for code in CODES),
                         [2, 2, 2, 3, 3, 3, 3])
        self.assertIn("\n".join(rows), self.paper)

    def test_gregory_without_the_human_event_grant(self):
        human = "suffered(word,human)"
        retained = dict(dialogue.DOCS["Gregory101"].claims)
        del retained[human]
        self.assertEqual(set(retained), {
            "mind(word)", "requires(intellect)", "!suffered(word,divine)", "theotokos(mary)",
        })
        # Loading the registered document would restore the withheld grant.
        trial = dialogue.Session(voices={"A": dialogue.Speaker(claims=retained.copy())})
        trial.turn(f"A ? {human}")
        trial.turn(f"A - {human}")
        trial.turn(f"A ? {human}")
        self.assertEqual(trial.voices["A"].lexicon, {})
        before, after = trial.samples[0], trial.samples[-1]
        for sample, grants, expected in (
            (before, set(retained), "open"),
            (after, set(retained) | {"!" + human}, "opposed"),
        ):
            books, local, query, verdict, _ = sample
            self.assertEqual((books, set(local), query, verdict), ((), grants, human, expected))
            self.assertEqual(backwards(grants, [human])[human], SYMBOL[verdict])

        finals = [
            dialogue.run([f"use {key}", f"A - {target}", f"A ? {human}"],
                         quiet=True).samples[-1][3]
            for key, target in (("Leo28", "fusion"), ("681", "fusion"), ("Nestorius", human))
        ]
        finals.append(after[3])
        self.assertEqual(finals, ["supported", "open", "opposed", "opposed"])
        self.assertEqual(len(set(finals)), 3)
        self.assertIn(f"| Human event withheld | {before[3].upper()} | {after[3].upper()} | "
                      f"{len(set(finals))} |", self.paper)

    def test_leo_and_controls(self):
        transcript = """use Leo28
A ? suffered(word,human)
A ? suffered(word,divine)
A - suffered(word,human)
A ? suffered(word,human)
A ? suffered(word,divine)"""
        self.assertIn(transcript, self.paper)
        session = dialogue.run(transcript.splitlines(), quiet=True)
        self.assertEqual([s[3] for s in session.samples],
                         ["supported", "open", "opposed", "both", "both", "open"])
        reduced = [line for line in transcript.splitlines() if "divine" not in line]
        for keep, expected in ((True, "both"), (False, "supported")):
            moves = [line for line in reduced if keep or " - " not in line]
            samples = dialogue.run(moves, quiet=True).samples
            self.assertEqual((samples[0][3], samples[-1][3]), ("supported", expected))
        human, divine = "suffered(word,human)", "suffered(word,divine)"
        self.assertEqual(set(dialogue.DOCS["Leo28"].claims), {"crucified(word,human)"})
        # Withhold the sole grant, then separately strengthen the contrast.
        self.assertEqual([dialogue.status(dialogue.close(), q) for q in (human, divine)],
                         ["open", "open"])
        rival = dialogue.close(["Leo28"], {"!" + divine: "trial"})
        self.assertEqual([dialogue.status(rival, q) for q in (human, divine)],
                         ["supported", "opposed"])
        # Unequal objections break the fixed-question binary code.
        other = dialogue.close(["Nestorius"], {"!" + human: "trial"})
        self.assertEqual(dialogue.status(other, human), "opposed")
        self.assertEqual(missed({("+", "-"): 1}, "+-"), 1)
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        self.assertIn("(translation-loss.md)", index)
        self.assertIn("(../../tests/test_research_translation_loss.py)", index)
