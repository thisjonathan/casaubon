"""Compare individual premise answers with a fresh pooled title query."""

import unittest
from collections import Counter
from itertools import combinations, product
from pathlib import Path

from casaubon.corpus import DOCS, RULES
from casaubon.dialogue import Session, close, status
from casaubon.theory import closure


ROOT = Path(__file__).resolve().parents[1]
TITLE = "theotokos(mary)"
PREMISES = ("born(child,mary,human)", "sameperson(child,word)", "god(word)")
QUESTIONS = tuple(product(("A", "B"), PREMISES))
WORD_BIRTH = "born(word,mary,human)"
EXTENDED = QUESTIONS + (("A", WORD_BIRTH), ("B", WORD_BIRTH))
PARTNERS = tuple(combinations(PREMISES, 2))


def title_table(vocabulary):
    states = [frozenset(grants) for n in range(len(vocabulary) + 1)
              for grants in combinations(vocabulary, n)]
    return {x: status(closure(x), TITLE) for x in states}


def observe(grants, questions=QUESTIONS):
    session = Session()
    session.turn("use none")
    for speaker, claim in grants:
        session.turn(f"{speaker} + {claim}")

    def ask(speaker, claim):
        session.turn(f"{speaker} ? {claim}")
        return session.samples[-1][3]

    answers = {key: ask(*key) for key in questions}
    titles = tuple(ask(s, TITLE) for s in ("A", "B", "A&B"))
    return answers, titles


class TitleObservationsTests(unittest.TestCase):
    def test_permission_trials_theorem_and_guide(self):
        module = ROOT / "agda/Pooling.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        body = module.read_text(encoding="utf-8").partition(
            "\nmodule PermissionTrials where")[2].partition("\nmodule ")[0]
        self.assertTrue(body, "Missing PermissionTrials module")
        article = guide.read_text(encoding="utf-8")
        for name in ("sufficient", "exclusive", "lowerBound"):
            self.assertIn(f"\n  {name} :", body)
            self.assertIn(f"[PermissionTrials.{name}](../../agda/Pooling.agda)", article)

    def test_permission_trials_against_filtered_closure(self):
        c, i, d = PREMISES
        vocabulary = (*PREMISES, WORD_BIRTH, TITLE, "!" + TITLE)
        states = [frozenset(xs) for n in range(7) for xs in combinations(vocabulary, n)]
        self.assertEqual(len(states), 64)
        settings = tuple(product((True, False), repeat=2))
        full, _, title_only, neither = settings
        fixed = [(full, frozenset(p)) for p in PARTNERS] + [
            (title_only, frozenset([d])), (neither, frozenset())]
        pairs = [(frozenset(), frozenset([x])) for x in (d, i, c)] + [
            (frozenset([c, i]), frozenset([WORD_BIRTH])),
            (frozenset([WORD_BIRTH, d]), frozenset([TITLE]))]

        columns = {}
        hits = Counter()
        for setting in settings:
            allowed = dict(zip(("birth", "title"), setting))
            rules = {k: v for k, v in RULES.items() if allowed.get(k, True)}
            # Pool direct grants first. Cache the closure of each possible union.
            answers = {x: status(closure(x, rules), TITLE) for x in states}
            for partner in states:
                trial = setting, partner
                col = columns[trial] = {x: answers[x | partner] for x in states}
                changed = [j for j, (a, b) in enumerate(pairs) if col[a] != col[b]]
                self.assertLessEqual(len(changed), 1, trial)
                if trial in fixed:
                    self.assertEqual(changed, [fixed.index(trial)])
                hits.update(changed)
        self.assertEqual(len(columns), 256)
        self.assertEqual([hits[j] for j in range(5)], [18, 2, 2, 8, 64])

        def partition(trials):
            groups = {}
            for x in states:
                row = tuple(columns[k][x] for k in trials)
                groups.setdefault(row, set()).add(x)
            return {frozenset(group) for group in groups.values()}

        self.assertEqual(len(partition([(full, p) for p in states])), 16)
        exhaustive = partition(columns)
        self.assertEqual(len(exhaustive), 22)
        self.assertEqual(partition(fixed), exhaustive)

        # Decode each sign from that sign alone, including conflicting rows.
        positive = {x: tuple(columns[k][x] in ("supported", "both") for k in fixed)
                    for x in states}
        negative = {x: columns[fixed[-1]][x] in ("opposed", "both") for x in states}
        for x, y in product(states, repeat=2):
            ci, cd, identity_divinity, word, direct = (
                a or b for a, b in zip(positive[x], positive[y]))
            expected = (ci and cd and identity_divinity, direct, ci and word, direct)
            for setting, support in zip(settings, expected):
                actual = columns[setting, y][x]
                self.assertEqual((actual in ("supported", "both"), actual in ("opposed", "both")),
                                 (support, negative[x] or negative[y]), (setting, x, y))

        def baseline(grants):
            return tuple(columns[s, frozenset()][grants] for s in settings)

        cyril = frozenset(vocabulary).intersection(DOCS["431"].claims)
        self.assertEqual(cyril, {c, i, d})
        self.assertEqual(baseline(cyril), ("supported", "open", "open", "open"))
        self.assertEqual(baseline(cyril | {WORD_BIRTH}),
                         ("supported", "open", "supported", "open"))
        self.assertEqual(baseline(cyril | {TITLE}), ("supported",) * 4)
        for key in ("Gregory101", "1994"):
            self.assertEqual(baseline(frozenset(vocabulary).intersection(DOCS[key].claims)),
                             ("supported",) * 4)

    def test_finite_partner_theorem_and_guide(self):
        module = ROOT / "agda/Pooling.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        body = module.read_text(encoding="utf-8").partition(
            "  module FinitePartners where")[2].partition("\nmodule ")[0]
        self.assertTrue(body, "Missing FinitePartners module")
        article = guide.read_text(encoding="utf-8")
        for name in ("necessary", "sufficient", "recoverPool"):
            self.assertIn(f"\n      {name} :", body)
            self.assertIn(f"[PooledTitle.FinitePartners.Family.{name}](../../agda/Pooling.agda)",
                          article)
        self.assertIn("Calibration → Sufficient → Separates", body)
        self.assertIn("Separates → Sufficient", body)
        self.assertIn("decode {Γ}", body)
        self.assertIn("nine distinct projections", article)
        self.assertIn("six to eight, then twelve and finally sixteen", article)

    def test_every_family_of_title_columns(self):
        vocabulary = (*PREMISES, WORD_BIRTH, TITLE, "!" + TITLE)
        answers = title_table(vocabulary)
        states = list(answers)
        self.assertEqual(len(states), 64)
        # Compute the whole square before identifying equal columns.
        columns = sorted({tuple(answers[x | y] for x in states) for y in states})
        self.assertEqual(len(columns), 16)

        # A selected column retains both bits of every complete row.
        codes = {"open": 0, "supported": 1, "opposed": 2, "both": 3}
        rows = {sum(codes[v] << (2 * j) for j, v in enumerate(row))
                for row in zip(*columns)}
        self.assertEqual(len(rows), 16)
        contrasts = []
        for grant in (*PREMISES, "!" + TITLE):
            i = states.index(frozenset([grant]))
            contrasts.append(sum(1 << j for j, col in enumerate(columns)
                                 if col[0] != col[i]))

        disagreements = adequate = 0
        for family in range(1 << len(columns)):
            separates = all(family & mask for mask in contrasts)
            keep = sum(3 << (2 * j) for j in range(len(columns)) if family & (1 << j))
            complete = len({row & keep for row in rows}) == len(rows)
            disagreements += separates != complete
            adequate += complete
        self.assertEqual(disagreements, 0)
        # Each positive contrast needs one of two variants (with or without
        # denial). Exclude families consisting entirely of denying partners.
        self.assertEqual([mask.bit_count() for mask in contrasts], [2, 2, 2, 8])
        self.assertEqual(adequate, 3**3 * 2**10 - 2**5)

    def test_documentary_unions_and_silence(self):
        vocabulary = frozenset((*PREMISES, WORD_BIRTH, TITLE, "!" + TITLE))
        # Projection commutes with union. No rule can introduce a relevant
        # sign from outside the projection.
        for rule in RULES.values():
            if rule.conclusion in vocabulary:
                self.assertTrue(vocabulary.issuperset(rule.premises))
        partners = {frozenset()}
        for document in DOCS.values():
            grants = vocabulary.intersection(document.claims)
            partners |= {p | grants for p in partners}
        self.assertEqual(len(partners), 9)
        self.assertEqual(vocabulary.intersection(DOCS["Nestorius"].claims),
                         {PREMISES[2]})
        for p in partners:
            if WORD_BIRTH in closure(p):
                self.assertIn(PREMISES[2], closure(p))
            local = dict.fromkeys(p, "partner")
            self.assertEqual(status(close(["Nestorius"], local), TITLE),
                             status(close(local=local), TITLE), p)

        answers = title_table(sorted(vocabulary))
        columns = {tuple(answers[x | p] for x in answers) for p in partners}
        self.assertEqual(columns, {tuple(answers[x | p] for x in answers)
                                   for p in (set(), {PREMISES[2]}, {TITLE})})

        def classes():
            return len({tuple(answers[x | p] for p in partners) for x in answers})

        counts = [classes()]
        for pair in PARTNERS:
            partners.add(frozenset(pair))
            counts.append(classes())
        self.assertEqual(counts, [6, 8, 12, 16])

    def test_three_partner_theorem_and_documentary_trials(self):
        module = ROOT / "agda/Pooling.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        body = module.read_text(encoding="utf-8").partition(
            "  module ThreePartners where")[2].partition("\nmodule ")[0]
        self.assertTrue(body, "Missing ThreePartners module")
        article = guide.read_text(encoding="utf-8")
        for name in ("covered", "negative", "decode"):
            self.assertIn(f"\n    {name} :", body)
            link = f"[PooledTitle.ThreePartners.{name}](../../agda/Pooling.agda)"
            self.assertIn(link, article)
        section = article.partition("[PooledTitle.ThreePartners.decode]")[2].partition("\n## ")[0]
        trial, end, _ = section.partition("```text\n")[2].partition("```")
        self.assertTrue(end)
        lines = trial.splitlines()
        self.assertEqual(lines[:4], ["use none", "B uses Nestorius",
                                     f"A ? {TITLE}", f"A&B ? {TITLE}"])
        for book in ("431", "Gregory101", "1994", "Nestorius"):
            session = Session()
            results = []
            for line in lines:
                session.turn(line.replace("Nestorius", book))
                if " ? " in line:
                    results.append(session.samples[-1][:4])
            expected = (("open", "supported", "open", "open") if book == "Nestorius"
                        else ("supported",) * 4)
            self.assertEqual(results, [((), (), TITLE, "open")] + [
                ((book,), grants, TITLE, verdict)
                for grants, verdict in zip(((), *PARTNERS), expected)
            ])

    def test_three_partner_decoder_against_closure(self):
        vocabulary = (*PREMISES, WORD_BIRTH, TITLE, "!" + TITLE)
        states = [frozenset(grants) for n in range(len(vocabulary) + 1)
                  for grants in combinations(vocabulary, n)]

        def verdict(grants):
            return status(close(local=dict.fromkeys(grants, "trial")), TITLE)

        reports = {x: tuple(verdict(x.union(pair)) for pair in PARTNERS) for x in states}
        self.assertEqual(len(set(reports.values())), 16)
        # On the eight subsets of C, I, D, each partner tests its missing premise.
        for x in states:
            if x.issubset(PREMISES):
                self.assertEqual(reports[x], tuple("supported" if p in x else "open"
                                                   for p in reversed(PREMISES)))
        for i in range(3):
            self.assertEqual(len({row[:i] + row[i + 1:] for row in reports.values()}), 8)

        counts = Counter()
        for x, y in product(states, repeat=2):
            a, b = reports[x], reports[y]
            positive = all(p in ("supported", "both") or q in ("supported", "both")
                           for p, q in zip(a, b))
            negative = any(v in ("opposed", "both") for v in (a[0], b[0]))
            decoded = (("open", "opposed"), ("supported", "both"))[positive][negative]
            self.assertEqual(decoded, verdict(x | y), (x, y))
            counts[decoded] += 1
        self.assertEqual(counts, {"open": 85, "supported": 939, "opposed": 255, "both": 2817})

    def test_unrestricted_title_theorems_and_trial(self):
        module = ROOT / "agda/Pooling.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        body = module.read_text(encoding="utf-8").partition(
            "module PooledTitle where")[2].partition("\nmodule ")[0]
        self.assertTrue(body, "Missing PooledTitle module")
        article = guide.read_text(encoding="utf-8")
        for name in ("affirmation", "denial", "predict"):
            self.assertIn(f"\n  {name} :", body)
            link = f"[PooledTitle.{name}](../../agda/Pooling.agda)"
            self.assertIn(link, article)
        section = article.partition("[PooledTitle.predict]")[2].partition("\n## ")[0]
        trial, end, _ = section.partition("```text\n")[2].partition("```")
        self.assertTrue(end)
        self.assertEqual(trial.splitlines(), [
            "use none", "B uses Nestorius", f"A + {WORD_BIRTH}", f"A - {TITLE}",
            "B ? god(word)", f"A ? {TITLE}", f"B ? {TITLE}", f"A&B ? {TITLE}",
        ])

    def test_documentary_title_and_local_objections(self):
        def trial(book, birth, denial):
            session = Session()
            session.turn("use none")
            session.turn(f"B uses {book}")
            if birth:
                session.turn(f"A + {WORD_BIRTH}")
            if denial:
                session.turn(f"A - {TITLE}")

            def ask(voice, question):
                session.turn(f"{voice} ? {question}")
                return session.samples[-1][3]

            answers = {("B", "god(word)"): ask("B", "god(word)")}
            titles = tuple(ask(s, TITLE) for s in ("A", "B", "A&B"))
            answers.update({q: ask(*q) for q in EXTENDED if q not in answers})
            return answers, titles

        for birth, denial, expected in (
            (False, False, "open"), (True, False, "supported"),
            (False, True, "opposed"), (True, True, "both"),
        ):
            with self.subTest(birth=birth, denial=denial):
                answers, titles = trial("Nestorius", birth, denial)
                positive = {("B", "god(word)")}
                if birth:
                    positive.add(("A", WORD_BIRTH))
                self.assertEqual(answers, {q: "supported" if q in positive else "open"
                                           for q in EXTENDED})
                self.assertEqual(titles, ("opposed" if denial else "open", "open", expected))

        answers, titles = trial("Gregory101", False, False)
        self.assertEqual(set(answers.values()), {"open"})
        self.assertEqual(titles, ("open", "supported", "supported"))

    def test_all_distributions(self):
        counts = Counter()
        for mask in product((False, True), repeat=len(QUESTIONS)):
            grants = [q for q, include in zip(QUESTIONS, mask) if include]
            answers, (a, b, pool) = observe(grants)
            for key, verdict in answers.items():
                self.assertEqual(verdict, "supported" if key in grants else "open")
            for voice, verdict in zip(("A", "B"), (a, b)):
                complete = all((voice, p) in grants for p in PREMISES)
                self.assertEqual(verdict, "supported" if complete else "open", grants)
            covered = all("supported" in (answers["A", p], answers["B", p])
                          for p in PREMISES)
            self.assertEqual(pool, "supported" if covered else "open", grants)
            counts[pool] += 1
        self.assertEqual(counts, {"supported": 27, "open": 37})

    def test_each_individual_answer_can_matter(self):
        for voice, other in (("A", "B"), ("B", "A")):
            for p in PREMISES:
                rest = [(other, q) for q in PREMISES if q != p]
                before, titles = observe(rest)
                after, more = observe(rest + [(voice, p)])
                self.assertEqual(titles, ("open", "open", "open"))
                self.assertEqual(more, ("open", "open", "supported"))
                self.assertEqual(before[voice, p], "open")
                self.assertEqual(after, {**before, (voice, p): "supported"})

    def test_direct_title_bypasses_questions(self):
        answers, titles = observe([("A", TITLE)])
        self.assertEqual(set(answers.values()), {"open"})
        self.assertEqual(titles, ("supported", "open", "supported"))

    def test_direct_word_birth_bypasses_identity(self):
        answers, titles = observe([("A", "born(word,mary,human)"), ("B", "god(word)")])
        self.assertEqual(answers, {q: "supported" if q == ("B", "god(word)") else "open"
                                   for q in QUESTIONS})
        self.assertEqual(titles, ("open", "open", "supported"))
        baseline, before = observe([("B", "god(word)")])
        self.assertEqual(baseline, answers)
        self.assertEqual(before, ("open", "open", "open"))

    def test_word_birth_observation_is_needed(self):
        module = ROOT / "agda/Pooling.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        body = module.read_text(encoding="utf-8").partition("module WordBirthObservations where")[2]
        self.assertIn("\n  noOriginalPredictor :", body)
        self.assertIn("[WordBirthObservations.noOriginalPredictor](../../agda/Pooling.agda)",
                      guide.read_text(encoding="utf-8"))

    def test_all_distributions_with_word_birth(self):
        child, identity, deity = PREMISES
        counts = Counter()
        split_only = 0
        for mask in product((False, True), repeat=len(EXTENDED)):
            grants = {q for q, include in zip(EXTENDED, mask) if include}
            answers, titles = observe(sorted(grants), EXTENDED)
            for speaker, title in zip(("A", "B", "A&B"), titles):
                local = {p for s, p in grants if s in speaker.split("&")}
                born = WORD_BIRTH in local or {child, identity} <= local
                if speaker != "A&B":
                    for p in PREMISES:
                        self.assertEqual(answers[speaker, p],
                                         "supported" if p in local else "open", grants)
                    self.assertEqual(answers[speaker, WORD_BIRTH],
                                     "supported" if born else "open", grants)
                self.assertEqual(title, "supported" if born and deity in local else "open",
                                 grants)
            seen = {p for (_, p), v in answers.items() if v == "supported"}
            sufficient = deity in seen and (WORD_BIRTH in seen or {child, identity} <= seen)
            self.assertEqual(titles[2], "supported" if sufficient else "open", grants)
            counts[titles[2]] += 1
            if titles[2] == "supported" and WORD_BIRTH not in seen:
                split_only += 1
        self.assertEqual(counts, {"supported": 171, "open": 85})
        self.assertEqual(split_only, 6)

    def test_word_birth_reconstruction_declaration(self):
        module = ROOT / "agda/Pooling.agda"
        self.assertTrue(module.is_file())
        source = module.read_text(encoding="utf-8")
        namespace = "module WordBirthObservations where"
        self.assertIn(namespace, source.splitlines())
        self.assertIn("\n  reconstruct :", source.partition(namespace)[2])

    def test_word_birth_prediction_from_answers(self):
        module = ROOT / "agda/Pooling.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        body = module.read_text(encoding="utf-8").partition("module WordBirthObservations where")[2]
        self.assertIn("\n  predict :", body)
        self.assertIn("[WordBirthObservations.predict](../../agda/Pooling.agda)",
                      guide.read_text(encoding="utf-8"))

    def test_each_word_birth_answer_is_indispensable(self):
        for omitted, kept in (("A", "B"), ("B", "A")):
            with self.subTest(omitted=omitted):
                baseline = [(kept, "god(word)")]
                before, titles = observe(baseline, EXTENDED)
                after, more = observe(baseline + [(omitted, WORD_BIRTH)], EXTENDED)
                self.assertEqual(before, {q: "supported" if q in baseline else "open"
                                          for q in EXTENDED})
                self.assertEqual(after, {**before, (omitted, WORD_BIRTH): "supported"})
                self.assertEqual(titles, ("open", "open", "open"))
                self.assertEqual(more, ("open", "open", "supported"))

    def test_nine_answer_theorems_and_links(self):
        module = ROOT / "agda/Pooling.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        body = module.read_text(encoding="utf-8").partition("module WordBirthObservations where")[2]
        body = body.partition("\nmodule ")[0]
        article = guide.read_text(encoding="utf-8")
        for name in ("noPredictorWithoutA", "noPredictorWithoutB"):
            with self.subTest(declaration=name):
                self.assertIn(f"\n  {name} :", body)
            with self.subTest(link=name):
                self.assertIn(f"[WordBirthObservations.{name}](../../agda/Pooling.agda)", article)

    def test_word_birth_answers_do_not_identify_grants(self):
        child, identity, deity = PREMISES
        grants = [("A", child), ("A", identity), ("B", deity)]
        inferred = observe(grants, EXTENDED)
        self.assertEqual(inferred[0]["A", WORD_BIRTH], "supported")
        self.assertEqual(inferred[1], ("open", "open", "supported"))
        self.assertEqual(observe(grants + [("A", WORD_BIRTH)], EXTENDED), inferred)

        # Moving identity to B leaves neither speaker able to prove Word birth.
        split, titles = observe([("A", child), ("B", identity), ("B", deity)], EXTENDED)
        self.assertEqual([split[s, WORD_BIRTH] for s in ("A", "B")], ["open", "open"])
        self.assertEqual(titles, inferred[1])

    def test_word_birth_article_trial(self):
        guide = ROOT / "docs/laws/Conversation.md"
        self.assertTrue(guide.is_file())
        article = guide.read_text(encoding="utf-8")
        link = "[WordBirthObservations.reconstruct](../../agda/Pooling.agda)"
        self.assertIn(link, article)
        section = article.partition(link)[2].partition("\n## ")[0]
        _, fence, rest = section.partition("```text\n")
        self.assertTrue(fence)
        trial, end, _ = rest.partition("```")
        self.assertTrue(end)
        lines = trial.splitlines()
        self.assertEqual(lines, ["use none", f"A + {WORD_BIRTH}", "B + god(word)",
                                 f"A ? {WORD_BIRTH}", f"B ? {WORD_BIRTH}",
                                 f"A ? {TITLE}", f"B ? {TITLE}", f"A&B ? {TITLE}"])
        for omitted in (None, lines[1], lines[2]):
            session = Session()
            actual = []
            for line in lines:
                if line != omitted:
                    session.turn(line)
                    if " ? " in line:
                        actual.append(session.samples[-1][3])
            self.assertEqual(actual, ["open" if omitted == lines[1] else "supported",
                                      "open", "open", "open", "open" if omitted else "supported"])

    def test_article_tracks_pooling_declarations(self):
        module = ROOT / "agda/Pooling.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        source = module.read_text(encoding="utf-8")
        article = guide.read_text(encoding="utf-8")
        self.assertIn("noVerdictCombiner :", source)
        self.assertIn("[Pooling.noVerdictCombiner](../../agda/Pooling.agda)", article)
        namespace = "module TitleObservations where"
        self.assertIn(namespace, source.splitlines())
        body = source.partition(namespace)[2]
        for name in ("reconstruct", "predict"):
            self.assertIn(f"\n  {name} :", body)
            self.assertIn(f"[TitleObservations.{name}](../../agda/Pooling.agda)", article)

    def test_article_trial_and_deletions(self):
        guide = ROOT / "docs/laws/Conversation.md"
        self.assertTrue(guide.is_file())
        article = guide.read_text(encoding="utf-8")
        _, heading, section = article.partition("## Which questions recover the pooled proof?")
        self.assertTrue(heading)
        _, fence, rest = section.partition("\n## ")[0].partition("```text\n")
        self.assertTrue(fence)
        trial, end, _ = rest.partition("```")
        self.assertTrue(end)
        lines = trial.splitlines()
        grants = ["A + born(child,mary,human)", "B + god(word)", "B + sameperson(child,word)"]
        self.assertEqual(lines[:4], ["use none", *grants])
        questions = [(s, p) for p in PREMISES for s in ("A", "B")]
        questions.extend((s, TITLE) for s in ("A", "B", "A&B"))
        self.assertEqual(lines[4:], [f"{s} ? {p}" for s, p in questions])
        for omitted in [None, *grants]:
            session = Session()
            actual = []
            for line in lines:
                if line != omitted:
                    session.turn(line)
                    if " ? " in line:
                        actual.append(session.samples[-1][3])
            retained = set(grants) - {omitted}
            expected = ["supported" if f"{s} + {p}" in retained else "open"
                        for s, p in questions[:6]]
            expected.extend(["open", "open", "open" if omitted else "supported"])
            self.assertEqual(actual, expected, omitted)
