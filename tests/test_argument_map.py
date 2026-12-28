"""Offline signed argument maps."""
from contextlib import redirect_stderr
from dataclasses import replace
from html import escape
from importlib.util import find_spec
from inspect import Parameter, signature
import io
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from casaubon import catalog
from casaubon.registry import ROOT


class ArgumentMapTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.argument_map"), "missing map generator")
        from casaubon import argument_map
        self.api = argument_map

    def require_omissions(self):
        parameters = signature(self.api.render).parameters
        self.assertIn("omissions", parameters)
        self.assertEqual(parameters["omissions"].kind, Parameter.KEYWORD_ONLY)

    def require_without_rules(self):
        parameters = signature(self.api.render).parameters
        self.assertIn("without_rules", parameters)
        self.assertEqual(parameters["without_rules"].kind, Parameter.KEYWORD_ONLY)

    def test_rule_selection_and_cli_preserve_saved_map_on_error(self):
        self.require_without_rules()
        q = "suffered(word,human)"
        docs = ["Cyril12"]
        baseline = self.api.render(q, docs)
        self.assertEqual(baseline, self.api.render(q, docs, without_rules=()))
        for bad in ("cross", None, [1], ["cross", "unknown"]):
            with self.assertRaisesRegex(ValueError, "rule"):
                self.api.render(q, docs, without_rules=bad)
        with TemporaryDirectory() as folder:
            path = Path(folder) / "map.html"
            args = [*docs, q, "--omit", *docs, q, "--output", str(path),
                    "--without-rule", "cross", "--without-rule", "cross"]
            for saved in (None, b"saved"):
                if saved:
                    path.write_bytes(saved)
                errors = io.StringIO()
                with redirect_stderr(errors), self.assertRaises(SystemExit) as caught:
                    self.api.main(args + ["--without-rule", "unknown"])
                self.assertEqual(caught.exception.code, 2)
                self.assertIn("Unknown rule 'unknown'", errors.getvalue())
                self.assertEqual(path.read_bytes() if path.exists() else None, saved)
            self.api.main(args + ["--without-rule", "passion"])
            page = path.read_text("utf-8")
        self.assertEqual(page, self.api.render(q, docs, omissions=[("Cyril12", q)],
                                               without_rules=iter(["passion", "cross"])))
        header, body = page.split("</header>")
        self.assertIn("Hypothetical reading", header)
        self.assertEqual(header.count("Withheld rule · cross"), 1)
        self.assertIn("Withheld rule · passion", header)
        self.assertNotIn("<summary>", body)
        self.assertEqual(self.api.render(q, docs), baseline)

    def test_cyril_rule_withdrawal_preserves_the_crucifixion_grant(self):
        self.require_without_rules()
        q = "suffered(word,human)"
        docs = ["Cyril12"]
        omit = [("Cyril12", q)]
        shorter = self.api.render(q, docs, omissions=omit)
        self.assertIn(f"<h1>SUPPORTED · {q}</h1>", shorter)
        self.assertIn("Rule · cross", shorter)
        trial = self.api.render(q, docs, omissions=omit, without_rules=["cross"])
        self.assertIn(f"<h1>OPEN · {q}</h1>", trial)
        self.assertIn("Blocked rule · passion", trial)
        self.assertNotIn("cross", trial.split("</header>")[1])
        premise = self.api.render("crucified(word,human)", docs, omissions=omit, without_rules=["cross"])
        self.assertIn("Direct grant · Cyril12", premise)
        self.assertIn("Transcription · cyril-cross", premise)
        restored = self.api.render(q, docs, without_rules=["cross"])
        self.assertIn(f"<h1>SUPPORTED · {q}</h1>", restored)
        self.assertIn("Hypothetical reading", restored)
        self.assertIn("Direct grant · Cyril12", restored)
        self.assertNotIn("Rule · cross", restored)
        local = self.api.render(q, docs, {q: "reader"}, omissions=omit, without_rules=["cross"])
        self.assertIn(f"<h1>SUPPORTED · {q}</h1>", local)
        self.assertIn("Origin · reader", local)
        guide = (ROOT / "docs/argument-map/README.md").read_text("utf-8")
        self.assertIn(f"--omit Cyril12 '{q}' --without-rule cross --output", guide)

    def test_pooled_rule_withdrawals_agree_with_both_proof_counts(self):
        self.require_without_rules()
        from casaubon.provenance import explore, surviving_proof_counts
        q = "suffered(word,human)"
        docs = ["Cyril12", "Leo28", "431"]
        omit = [("Cyril12", q)]
        report = explore(q, docs, limit=1)
        for rules, expected in [((), 3), (("cross",), 1), (("passion",), 2),
                                (("cross", "passion"), 0)]:
            counts = surviving_proof_counts(report, grants=omit, rules=rules)
            self.assertEqual(counts, {q: expected, "!" + q: 0})
            for limit in (64, 1):
                page = self.api.render(q, docs, omissions=omit, without_rules=rules, limit=limit)
                for sign, count in counts.items():
                    verdict = "SUPPORTED" if count else "OPPOSED" if any(counts.values()) else "OPEN"
                    self.assertIn(f'<p class="claim"><b>{verdict} · {sign}</b>', page)
                if limit == 64:
                    body = page.split("</header>")[1]
                    for rule, key, leaves in (("passion", "431", 2), ("cross", "Cyril12", 1),
                                              ("cross", "Leo28", 1)):
                        self.assertEqual(f"Rule · {rule}" in body, rule not in rules)
                        self.assertNotIn(f"Blocked rule · {rule}", body)
                        self.assertEqual(body.count(f"Direct grant · {key}"), 0 if rule in rules else leaves)
                else:
                    self.assertEqual(page.count("1 of 1 nodes used"), 2)
                    self.assertEqual("TRUNCATED" in page, bool(expected))

    def test_withheld_intermediate_rule_blocks_only_its_consumer(self):
        self.require_without_rules()
        page = self.api.render("!theotokos(mary)", ["431"], without_rules=["birth"])
        self.assertIn("<h1>OPEN · !theotokos(mary)</h1>", page)
        self.assertIn("Blocked rule · title", page)
        self.assertIn("Missing · born(word,mary,human)", page)
        self.assertNotIn("· birth</summary>", page)

    def test_omissions_validate_selected_direct_grants_before_writing(self):
        self.require_omissions()
        query = "suffered(word,human)"
        baseline = self.api.render(query, ["Leo28"])
        self.assertEqual(baseline, self.api.render(query, ["Leo28"], omissions=()))
        with TemporaryDirectory() as folder:
            path = Path(folder) / "map.html"
            path.write_bytes(b"saved")
            # Cyril is unselected. Leo derives the event but never grants it.
            for key in ("Cyril12", "Leo28"):
                with self.assertRaisesRegex(ValueError, "direct grant"):
                    self.api.render(query, ["Leo28"], omissions=[(key, query)])
                errors = io.StringIO()
                with redirect_stderr(errors), self.assertRaises(SystemExit) as caught:
                    self.api.main(["Leo28", query, "--omit", key, query, "--output", str(path)])
                self.assertEqual(caught.exception.code, 2)
                self.assertIn("direct grant", errors.getvalue())
                self.assertEqual(path.read_bytes(), b"saved")

    def test_cyril_omission_keeps_cross_and_labels_withheld_mapping(self):
        self.require_omissions()
        query = "suffered(word,human)"
        omit = ("Cyril12", query)
        page = self.api.render(query, ["Cyril12"], omissions=iter([omit, omit]))
        self.assertEqual(page, self.api.render(query, ["Cyril12"], omissions=[omit]))
        self.assertIn(f"<h1>SUPPORTED · {query}</h1>", page)
        self.assertIn("Hypothetical reading", page)
        self.assertIn(f"Withheld direct grant · Cyril12 · {query}", page)
        self.assertEqual(page.count("Direct grant · Cyril12"), 1)
        self.assertIn("Rule · cross", page)
        self.assertEqual(page.count("Transcription · cyril-cross"), 1)
        self.assertIn("Current ground</b> · crucified(word,human)", page)
        self.assertIn(f"<li>Withheld · {query}</li>", page)
        self.assertNotIn(f"<li>{query}</li>", page)
        pooled = self.api.render(query, ["Cyril12", "Gregory101", "Leo28"], omissions=[omit])
        for key in ("Cyril12", "Gregory101", "Leo28"):
            self.assertEqual(pooled.count(f"Direct grant · {key}"), 1)

    def test_repeated_omit_blocks_cross_and_local_restores_only_event(self):
        self.require_omissions()
        query = "suffered(word,human)"
        premise = "crucified(word,human)"
        omitted = [("Cyril12", query), ("Cyril12", premise)]
        with TemporaryDirectory() as folder:
            path = Path(folder) / "map.html"
            args = ["Cyril12", query, "--omit", *omitted[0], "--omit", *omitted[1],
                    "--output", str(path)]
            for local, verdict in (({}, "OPEN"), ({query: "command line"}, "SUPPORTED")):
                self.api.main(args + (["--local", query] if local else []))
                page = path.read_text("utf-8")
                self.assertIn("Blocked rule · cross", page)
                self.assertIn(f"Missing · {premise}", page)
                self.assertNotIn("Direct grant · Cyril12", page)
                self.assertNotIn("cyril-cross", page)
                self.assertEqual(page.count("Hypothetical local grant</b>"), len(local))
                for limit in (1, 64, 256):
                    trial = self.api.render(query, ["Cyril12"], local, omissions=omitted, limit=limit)
                    self.assertIn(f"<h1>{verdict} · {query}</h1>", trial)
                    if limit == 64:
                        self.assertEqual(trial, page)
                    if limit == 1:
                        self.assertIn("TRUNCATED", trial)

    def test_gregory_withholds_one_mapping_at_shared_locator(self):
        self.require_omissions()
        event = "suffered(word,human)"
        divine = "suffered(word,divine)"
        for query, verdict in ((event, "OPEN"), (divine, "OPPOSED"), ("theotokos(mary)", "SUPPORTED")):
            page = self.api.render(query, ["Gregory101"], omissions=[("Gregory101", event)])
            self.assertIn(f"<h1>{verdict} · {query}</h1>", page)
            if query == divine:
                self.assertIn("Transcription · gregory-passion", page)
                self.assertIn(f"<li>Withheld · {event}</li>", page)
        page = self.api.render(divine, ["Gregory101"], omissions=[("Gregory101", "!" + divine)])
        self.assertIn(f"<h1>OPEN · {divine}</h1>", page)
        guide = (ROOT / "docs/argument-map/README.md").read_text("utf-8")
        self.assertIn(f"--omit Gregory101 '{event}' --output gregory.html", guide)

    def test_alternatives_keep_each_leaf_and_its_own_transcription(self):
        query = "suffered(word,human)"
        docs = ("Cyril12", "Leo28", "431", "Leo28")
        page = self.api.render(query, docs)
        self.assertEqual(page, self.api.render(query, docs))
        self.assertIn("SUPPORTED", page)
        self.assertEqual(page.count("Direct grant · Cyril12"), 2)
        self.assertEqual(page.count("Direct grant · Leo28"), 1)
        self.assertEqual(page.count("cyril-cross"), 2)
        # The same excerpt grounds the conclusion and a premise of cross.
        cyril_excerpts = re.findall(r"<aside><b>Transcription · cyril-cross (.*?)</aside>", page)
        self.assertEqual([re.findall(r"<li>(.*?)</li>", item) for item in cyril_excerpts],
                         [["crucified(word,human)"], [query]])
        self.assertEqual(page.count("leo-cross"), 1)
        self.assertIn("Rule · passion", page)
        cross = page.split("Rule · cross")[1]
        self.assertIn("crucified(word,human)", cross)
        cyril, leo = cross.split("Direct grant · Leo28")
        self.assertIn("Twelve Anathemas, 12", cyril)
        self.assertIn("cyril-cross", cyril)
        self.assertNotIn("leo-cross", cyril)
        self.assertIn("Signed grant</b> · crucified(word,human)", leo)
        self.assertIn("Et rursum Filius Dei", leo)
        self.assertIn("Letter 28 to Flavian, V, opening paragraph", leo)

    def test_cyril_source_labels_distinguish_grants_at_the_cutoff(self):
        query = "suffered(word,human)"
        premise = "crucified(word,human)"
        prefix = "Direct grant · Cyril12 · Twelve Anathemas, 12 · "
        passage = next(p for p in catalog.load() if p.id == "cyril-cross")
        for limit, grants in ((5, [query, premise]), (4, [query])):
            with self.subTest(limit=limit):
                page = self.api.render(query, ["Cyril12"], limit=limit)
                panel = page.split('<section id="query"')[1].split("</section>")[0]
                labels = re.findall(r"<details><summary>(.*?)</summary>", panel)
                self.assertEqual(labels, [prefix + grant for grant in grants])
                self.assertIn(f"SUPPORTED · {query}", panel)
                self.assertIn(f"{limit} of {limit} nodes used", panel)
                self.assertIn("TRUNCATED · Further branches omitted.", panel)
                excerpts = re.findall(r"<aside>(.*?)</aside>", panel)
                self.assertEqual(len(excerpts), len(grants))
                for excerpt, grant in zip(excerpts, grants):
                    self.assertIn("Transcription · cyril-cross", excerpt)
                    self.assertIn(escape(passage.excerpt), excerpt)
                    self.assertIn(f"Current ground</b> · {grant}", excerpt)
                    self.assertEqual(re.findall(r"<li>(.*?)</li>", excerpt),
                                     [premise if grant == query else query])

        guide = (ROOT / "docs/argument-map/README.md").read_text("utf-8")
        self.assertIn(f"Cyril12 '{query}' --limit 5 --output cyril.html", guide)
        self.assertIn("Tab Tab Tab Enter Space Tab Tab Enter Space", guide)

    def test_quicumque_mappings_are_context_only(self):
        query = "proceeds(spirit,word)"
        page = self.api.render(query, ["Quicumque"])
        excerpt = page.split("<aside>")[-1].split("</aside>")[0]
        self.assertIn("quicumque-spirit", excerpt)
        self.assertIn(f"Current ground</b> · {query}", excerpt)
        self.assertIn("Other editorial mappings", excerpt)
        self.assertEqual(re.findall(r"<li>(.*?)</li>", excerpt),
                         ["proceeds(spirit,father)", "!created(spirit)"])

        exact = self.api.render(query, ["Quicumque"], limit=4)
        self.assertIn(excerpt, exact)
        self.assertIn("4 of 4 nodes used", exact)
        self.assertIn("3 of 4 nodes used", exact)
        self.assertNotIn("TRUNCATED", exact)
        self.assertEqual(exact.count("Ground 1 of 1"), 1)
        self.assertIn(f"SUPPORTED · {query}", exact)
        self.assertIn(f"OPPOSED · !{query}", exact)
        with patch.object(catalog, "load", return_value=[]):
            baseline = self.api.render(query, ["Quicumque"], limit=4)
        self.assertEqual(exact.replace(f"<aside>{excerpt}</aside>",
                                       "<p>No linked catalog excerpt.</p>"), baseline)

        guide = ROOT / "docs/argument-map/README.md"
        self.assertTrue(guide.is_file())
        self.assertIn(f"Quicumque '{query}' --limit 4 --output spirit.html",
                      guide.read_text("utf-8"))

    def test_mappings_stay_with_their_excerpt_and_escape_html(self):
        query = "!created(spirit)"
        passage = next(p for p in catalog.load() if p.id == "quicumque-spirit")
        payload = '</li><img src="x">&'
        other = replace(passage, id="second", grants=(query, payload))
        single = replace(passage, id="single", grants=(query,))
        with patch.object(catalog, "load", return_value=[passage, other, single]):
            page = self.api.render(query, ["Quicumque"])
        excerpts = re.findall(r"<aside>(.*?)</aside>", page)
        self.assertEqual(len(excerpts), 3)
        self.assertEqual([re.findall(r"<li>(.*?)</li>", item) for item in excerpts],
                         [["proceeds(spirit,father)", "proceeds(spirit,word)"],
                          [escape(payload)], []])
        self.assertNotIn("<img", page)
        self.assertNotIn("Other editorial mappings", excerpts[-1])
        self.assertNotIn("<ul>", excerpts[-1])

    def test_blocked_path_keeps_missing_and_established_premises(self):
        page = self.api.render("theotokos(mary)", ["Nestorius"])
        self.assertIn("Blocked rule · title", page)
        self.assertIn("Blocked rule · birth", page)
        self.assertIn("OPEN · sameperson(child,word)", page)
        self.assertIn("SUPPORTED · god(word)", page)
        self.assertIn("Direct grant · Nestorius", page)
        opposed = self.api.render("count(naturalwills,one)", ["681"])
        self.assertIn("OPPOSED · count(naturalwills,one)", opposed)
        self.assertIn("Missing · count(naturalwills,one)", opposed)

    def test_documented_nestorius_keyboard_route(self):
        guide = ROOT / "docs/argument-map/README.md"
        self.assertTrue(guide.is_file())
        instructions = guide.read_text("utf-8")
        page = self.api.render("theotokos(mary)", ["Nestorius"])
        controls = re.findall(r'<(a|summary)\b([^>]*)>([^<]*)</\1>', page)
        order = [(tag, label) for tag, _, label in controls]
        self.assertEqual(order, [
            ("a", "Query"), ("a", "Opposite"),
            ("summary", "Blocked rule · title"),
            ("summary", "Blocked rule · birth"),
            ("summary", "Direct grant · Nestorius · Reply on impassibility and the Marian title · god(word)"),
        ])
        self.assertIn('href="#query"', controls[0][1])
        self.assertIn('href="#opposite"', controls[1][1])
        self.assertRegex(page, r'<section\b[^>]*id="opposite"[^>]*tabindex="-1"')
        self.assertEqual(page.count("<details open>"), 2)
        self.assertIn("<details><summary>Direct grant · Nestorius", page)

        source = len(order) - 1
        opposite = order.index(("a", "Opposite"))
        keys = ["Tab"] * (source + 1) + ["Enter"]
        keys += ["Shift+Tab"] * (source - opposite) + ["Enter"]
        self.assertIn("```text\n" + " ".join(keys) + "\n```", instructions)
        self.assertIn("let the page finish scrolling", " ".join(instructions.split()))
        self.assertIn("Home", instructions)

    def test_denial_first_and_independent_exact_bounds(self):
        q = "!priorabsence(word)"
        docs = ["325", "Arius"]
        page = self.api.render(q, docs, limit=2)
        self.assertIn("BOTH · !priorabsence(word)", page)
        self.assertNotIn("TRUNCATED", page)
        first, second = page.split('<section id="opposite"')
        self.assertIn("Direct grant · 325", first)
        self.assertIn(f" · {q}</summary>", first)
        self.assertIn("Direct grant · Arius", second)
        small = self.api.render(q, docs, {"priorabsence(word)": "trial"}, limit=2)
        self.assertEqual(small.count("TRUNCATED"), 1)
        self.assertIn("Direct grant · Arius", small)
        self.assertIn("BOTH · !priorabsence(word)", small)
        for bad in (0, -1, True, 1.5, 257):
            with self.assertRaises(ValueError):
                self.api.render(q, docs, limit=bad)

    def test_untrusted_text_and_workflow(self):
        payload = '</summary><script>alert("x")</script><img src=x>&'
        passage = next(p for p in catalog.load() if p.id == "leo-cross")
        with patch.object(catalog, "load", return_value=[replace(passage, excerpt=payload)]):
            page = self.api.render("crucified(word,human)", ["Leo28"],
                                   {"crucified(word,human)": payload})
        self.assertEqual(page.count(escape(payload)), 2)
        self.assertNotIn("<script", page)
        self.assertNotIn("<img", page)
        guide = ROOT / "docs/argument-map/README.md"
        self.assertTrue(guide.is_file())
        self.assertIn("-m casaubon.argument_map Cyril12 Leo28 431", guide.read_text("utf-8"))

    def test_cli_partial_write_preserves_destination_and_allows_retry(self):
        real_open = io.open

        def faulty_open(*args, **kwargs):
            stream = real_open(*args, **kwargs)
            if stream.writable():
                write = stream.write

                def partial_write(data):
                    write(data[:64])
                    stream.flush()
                    prefixes.append([p.read_bytes() for p in maps.iterdir() if p != target])
                    raise OSError("injected partial write")

                stream.write = partial_write
            return stream

        expected = self.api.render("fusion").encode("utf-8")
        for linked in (False, True):
            for saved in (b"previous map", None):
                with self.subTest(linked=linked, saved=saved), TemporaryDirectory() as folder:
                    root = Path(folder)
                    maps = root / "actual" / "maps"
                    maps.mkdir(parents=True)
                    target = maps / "map.html"
                    path = target
                    if linked:
                        (root / "actual" / "sub").mkdir()
                        (root / "link").symlink_to("actual/sub", target_is_directory=True)
                        path = root / "link" / ".." / "maps" / target.name
                    if saved is not None:
                        target.write_bytes(saved)
                    args = ["none", "fusion", "--output", str(path)]
                    errors = io.StringIO()
                    prefixes = []
                    with patch("io.open", faulty_open), redirect_stderr(errors):
                        with self.assertRaises(SystemExit) as caught:
                            self.api.main(args)
                    self.assertEqual(caught.exception.code, 2)
                    self.assertIn("injected partial write", errors.getvalue())
                    if saved is None:
                        self.assertFalse(target.exists())
                    else:
                        self.assertEqual(target.read_bytes(), saved)
                    self.assertEqual(prefixes, [[expected[:64]]])
                    self.assertIn(str(path), errors.getvalue())
                    self.assertEqual(list(maps.iterdir()), [] if saved is None else [target])

                    self.api.main(args)
                    self.assertEqual(target.read_bytes(), expected)
                    self.assertEqual(list(maps.iterdir()), [target])

    def test_cli_replaces_final_symlink_without_writing_through_it(self):
        with TemporaryDirectory() as folder:
            original = Path(folder) / "original.html"
            original.write_bytes(b"saved")
            path = Path(folder) / "map.html"
            path.symlink_to(original.name)
            self.api.main(["none", "fusion", "--output", str(path)])
            self.assertEqual(original.read_bytes(), b"saved")
            self.assertFalse(path.is_symlink())
            self.assertEqual(path.read_bytes(), self.api.render("fusion").encode("utf-8"))
            self.assertCountEqual(path.parent.iterdir(), [original, path])

    def test_cli_validation_preserves_destination(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "map.html"
            for saved in (None, b"previous map"):
                if saved is not None:
                    path.write_bytes(saved)
                with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as caught:
                    self.api.main(["none", "fusion", "--limit", "257", "--output", str(path)])
                self.assertEqual(caught.exception.code, 2)
                self.assertEqual(list(path.parent.iterdir()), [] if saved is None else [path])
                if saved is not None:
                    self.assertEqual(path.read_bytes(), saved)

    def test_cli_correct_document_then_formula_before_replacing_map(self):
        hint = "python3.12 -B -m casaubon list"
        with TemporaryDirectory() as folder:
            path = Path(folder) / "leo.html"
            saved = b"previous map"
            path.write_bytes(saved)

            def rejected(document):
                errors = io.StringIO()
                with redirect_stderr(errors), self.assertRaises(SystemExit) as caught:
                    self.api.main([document, "suffered(divine,human)", "--output", str(path)])
                self.assertEqual(caught.exception.code, 2)
                self.assertEqual(path.read_bytes(), saved)
                return errors.getvalue()

            error = rejected("Leo29")
            self.assertIn("Unknown source Leo29", error)
            self.assertNotIn("needs Person", error)
            self.assertIn(hint, error)
            self.assertNotIn("--sources", error)
            listing = subprocess.run([sys.executable, "-B", "-m", "casaubon", "list"],
                                     cwd=ROOT, capture_output=True, text=True, check=True)
            self.assertRegex(listing.stdout, r"\bLeo28\b")
            self.assertIn("suffered argument 1 needs Person, got divine (Nature)", rejected("Leo28"))

            query = "suffered(word,human)"
            self.api.main(["Leo28", query, "--output", str(path)])
            page = path.read_bytes()
            self.assertEqual(page, self.api.render(query, ["Leo28"]).encode("utf-8"))
            self.assertIn(f"<h1>SUPPORTED · {query}</h1>", page.decode("utf-8"))
            self.assertIn(b"leo-cross", page)

        guide = (ROOT / "docs/argument-map/README.md").read_text("utf-8")
        self.assertIn(hint, guide)
        self.assertIn(f"Leo28 '{query}' --output leo.html", guide)

    def test_cli_and_cut_inside_a_rule(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "map.html"
            self.api.main(["431", "theotokos(mary)", "--output", str(path), "--limit", "2"])
            page = path.read_text("utf-8")
        self.assertIn("SUPPORTED · theotokos(mary)", page)
        self.assertIn("Rule · title", page)
        self.assertIn("TRUNCATED", page)
        self.assertNotIn("Rule · birth", page)
