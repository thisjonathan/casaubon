"""Check the browser examples against the desk's actual direct links."""
import json
import re
import subprocess
import sys
import unittest
from contextlib import redirect_stderr
from html import unescape
from io import StringIO
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from casaubon import catalog, dialogue, reader
from casaubon.registry import DOCS, ROOT
from tests.test_reader import snapshot


class ReaderComparisonTests(unittest.TestCase):
    def test_short_write_leaves_destination_free_for_retry(self):
        page = reader.render()
        original_open = Path.open
        prefixes = []

        def short_open(path, mode="r", *args, **kwargs):
            stream = original_open(path, mode, *args, **kwargs)
            if mode == "x":
                write = stream.write

                def short_write(text):
                    count = write(text[:4096])
                    stream.flush()
                    prefixes.append(path.read_bytes())
                    return count

                stream.write = short_write
            return stream

        with TemporaryDirectory() as folder:
            destination = Path(folder) / "desk.html"
            args = ["--output", str(destination)]
            errors = StringIO()
            with patch.object(Path, "open", short_open), redirect_stderr(errors):
                try:
                    status = reader.main(args)
                except SystemExit as error:
                    status = error.code
            self.assertEqual(prefixes, [page[:4096].encode("utf-8")])
            self.assertFalse(destination.exists(), "published a truncated reading desk")
            self.assertEqual(list(Path(folder).iterdir()), [])
            self.assertEqual(status, 2)
            self.assertIn(str(destination), errors.getvalue())
            self.assertIn(f"short write (4096 of {len(page)} characters)", errors.getvalue())
            self.assertNotIn("Traceback", errors.getvalue())

            retry = subprocess.run([sys.executable, "-B", "-m", "casaubon.reader", *args],
                                   cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(retry.returncode, 0, retry.stderr)
            self.assertEqual(destination.read_bytes(), reader.render().encode("utf-8"))
            self.assertEqual(list(Path(folder).iterdir()), [destination])

    def test_incomplete_desk_publication(self):
        page = reader.render()
        original_open = Path.open
        other = b"another writer's desk\x00\xff"
        for fault in ("disk full", "short write", "close", "short and close",
                      "peer during failure", "peer before publication", "existing"):
            with self.subTest(fault=fault), TemporaryDirectory() as folder:
                destination = Path(folder) / "comparison desk.html"
                args = ["--output", str(destination)]
                if fault == "existing":
                    destination.write_bytes(other)
                prefixes = []
                size = 4 if fault == "short and close" else 1024

                def inject(path, mode="r", *args, **kwargs):
                    stream = original_open(path, mode, *args, **kwargs)
                    if mode != "x":
                        return stream
                    write, close = stream.write, stream.close

                    def partial(text):
                        count = write(text[:size])
                        stream.flush()
                        prefixes.append(path.read_bytes())
                        if fault.startswith("peer"):
                            peer = Path(folder) / "peer"
                            peer.write_bytes(other)
                            peer.replace(destination)
                        if fault in ("disk full", "peer during failure"):
                            raise OSError("disk full")
                        if fault in ("short write", "short and close"):
                            return count
                        return count + write(text[size:])

                    def fail_close():
                        close()
                        raise OSError("close failure")

                    stream.write = partial
                    if fault in ("close", "short and close"):
                        stream.close = fail_close
                    return stream

                errors = StringIO()
                with patch.object(Path, "open", inject), redirect_stderr(errors):
                    try:
                        reader.main(args)
                    except SystemExit as exc:
                        status = exc.code
                    else:
                        status = 0
                if fault != "existing":
                    self.assertEqual(prefixes, [page[:size].encode("utf-8")])
                occupied = fault == "existing" or fault.startswith("peer")
                if occupied:
                    self.assertEqual(destination.read_bytes(), other)
                else:
                    self.assertFalse(destination.exists())
                self.assertEqual(list(Path(folder).iterdir()), [destination] if occupied else [])
                self.assertEqual(status, 2)
                diagnostic = errors.getvalue()
                self.assertIn(str(destination), diagnostic)
                self.assertNotIn("Traceback", diagnostic)
                if fault in ("disk full", "peer during failure"):
                    self.assertIn("disk full", diagnostic)
                if fault in ("short write", "short and close"):
                    self.assertIn(f"short write ({size} of {len(page)} characters)", diagnostic)
                if fault in ("close", "short and close"):
                    self.assertIn("close failure", diagnostic)
                if fault in ("existing", "peer before publication"):
                    self.assertIn("refusing to overwrite", diagnostic)
                if not occupied:
                    self.assertIsNone(reader.main(args))
                    self.assertEqual(destination.read_bytes(), page.encode("utf-8"))

    def test_signed_grant_filter(self):
        page = reader.render()
        control = re.search(r'<select id="grant">(.*?)</select>', page, re.DOTALL)
        self.assertIsNotNone(control, "missing signed grant filter")
        self.assertIn('const grant = byId("grant")', page)
        listener = re.search(
            r'for \(const input of \[([^\]]+)\]\)\s*input\.addEventListener\("input", search\);',
            page)
        self.assertIsNotNone(listener, "missing search input listener")
        self.assertIn("grant", [name.strip() for name in listener[1].split(",")])
        options = re.findall(r'<option value="([^"]*)">([^<]*)</option>', control[1])
        passages = catalog.load()
        grants = sorted({g for p in passages for g in p.grants})
        self.assertEqual([(unescape(v), unescape(label)) for v, label in options],
                         [("", "All")] + [(g, g) for g in grants])
        self.assertIn("if (grant.value && !p.grants.includes(grant.value)) continue;", page)
        rows = [r["passage"] for r in snapshot(page)]
        for grant, expected in (
            ("priorabsence(word)", ["arius-before"]),
            ("!priorabsence(word)", ["nicaea-before"]),
            ("suffered(word,human)", ["cyril-cross", "gregory-passion"]),
        ):
            with self.subTest(grant=grant):
                self.assertEqual([p["id"] for p in rows if grant in p["grants"]], expected)

    def test_emitted_comparison_groups(self):
        page = reader.render()
        marker = '<script type="application/json" id="comparisons">'
        self.assertTrue(marker in page, "missing comparison data")
        data = json.loads(page.split(marker)[1].split("</script>")[0])
        rows = snapshot(page)
        passages = catalog.load()
        self.assertEqual([r["passage"]["id"] for r in rows], [p.id for p in passages])

        def citation(row, position):
            passage = row["passage"]
            grant = passage["grants"][position]
            return grant, passage["document"], row["mapping"]["locators"][grant]

        def direct(p):
            return [(g, p.document, DOCS[p.document].claims[g]) for g in p.grants]

        def unmatched(own, peer):
            return [c for c in own if all(c[0].removeprefix("!") != d[0].removeprefix("!")
                                          for d in peer)]

        for i, j in product(range(len(rows)), repeat=2):
            left, right = passages[i], passages[j]
            with self.subTest(pair=(left.id, right.id)):
                shared, opposite, only_a, only_b = data["groups"][data["pairs"][i][j]]
                a, b = direct(left), direct(right)
                for group, expected in (
                    (shared, [(x, y) for x in a for y in b if x[0] == y[0]]),
                    (opposite, [(x, y) for x in a for y in b if x[0] == dialogue.flip(y[0])]),
                ):
                    self.assertEqual([(citation(rows[i], x), citation(rows[j], y))
                                      for x, y in group], expected)
                self.assertEqual([citation(rows[i], x) for x in only_a], unmatched(a, b))
                self.assertEqual([citation(rows[j], y) for y in only_b], unmatched(b, a))

    def test_comparison_examples(self):
        page = reader.render()
        self.assertIn('id="comparison"', page)
        self.assertIn("compare(index.get(selected[0]), index.get(selected[1]))", page)
        rows = {r["passage"]["id"]: r for r in snapshot(page)}
        guide = (ROOT / "docs/reader/README.md").read_text(encoding="utf-8")
        plans = re.findall(r"```json\n(\{.*?\})\n```", guide, re.DOTALL)
        steps = [step for plan in plans for step in json.loads(plan)["steps"]]
        previews = [step for step in steps if "#comparison code" in step.get("expect", {})
                    and "#preview" in step["expect"]]
        self.assertEqual([step.get("focus") for step in previews], ["grant"] * 3 + ["matches"])
        ids = ("arius-before", "nicaea-before", "cyril-cross", "gregory-passion")
        for step, pid in zip(previews, ids):
            passage = rows[pid]["passage"]
            expected = step["expect"]
            self.assertEqual(expected["#preview"], [f"Greek · {passage['work']} · {passage['locator']}"])
            self.assertEqual(expected["article a"], ["#nicaea-son", "#nicaea-latin"])
            self.assertEqual(expected["#comparison code"], rows["nicaea-son"]["passage"]["grants"])
        checks = [step["expect"] for step in steps
                  if "#shared code" in step.get("expect", {})]
        self.assertTrue({
            ("#nicaea-son", "#nicaea-latin"),
            ("#arius-before", "#nicaea-before"),
            ("#nicaea-before", "#arius-before"),
            ("#nicaea-son", "#john-flesh-la"),
        }.issubset(tuple(c["article a"]) for c in checks))
        passages = {p.id: p for p in catalog.load()}
        for check in checks:
            left, right = [passages[name[1:]] for name in check["article a"]]
            with self.subTest(pair=(left.id, right.id)):
                a, b = set(left.grants), set(right.grants)
                self.assertEqual(check["#shared code"], [g for g in left.grants if g in b])
                opposite = [(g, dialogue.flip(g)) for g in left.grants if dialogue.flip(g) in b]
                self.assertEqual(check["#opposite code"], [g for pair in opposite for g in pair])
                citations = {}
                for side, p, other in (("A", left, b), ("B", right, a)):
                    unmatched = set(p.grants) - other - set(map(dialogue.flip, other))
                    self.assertEqual(check[f"#only{side} code"], [g for g in p.grants if g in unmatched])
                    self.assertEqual(rows[p.id]["passage"]["grants"], list(p.grants))
                    for g in p.grants:
                        locator = DOCS[p.document].claims[g]
                        self.assertEqual(rows[p.id]["mapping"]["locators"][g], locator)
                        citations[side, g] = f"{side} [{p.document}] · {locator}"
                ordered = [citations[side, g] for g in check["#shared code"] for side in "AB"]
                for g, h in opposite:
                    ordered.extend([citations["A", g], citations["B", h]])
                for side in "AB":
                    ordered.extend(citations[side, g] for g in check[f"#only{side} code"])
                self.assertEqual(check["#comparison small"], ordered)
