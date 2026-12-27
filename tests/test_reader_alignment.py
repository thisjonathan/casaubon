"""Check the proof coverage shipped to the comparison atlas."""
from contextlib import redirect_stderr
import io
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from casaubon import atlas, catalog
from tests.test_atlas import snapshot


class AtlasPublicationTests(unittest.TestCase):
    def failed_output(self, path):
        errors = io.StringIO()
        with redirect_stderr(errors):
            try:
                with self.assertRaises(SystemExit) as status:
                    atlas.main(["--output", str(path)])
            except (ValueError, OSError) as error:
                self.fail(f"uncaught CLI error: {error}")
        self.assertEqual(status.exception.code, 1)
        message = errors.getvalue()
        self.assertEqual(len(message.splitlines()), 1)
        self.assertNotIn("Traceback", message)
        return message

    def test_partial_write_and_recovery(self):
        self.check_partial_write("injected write failure")

    def test_short_write_and_recovery(self):
        self.check_partial_write("short write", short=True)

    def check_partial_write(self, diagnostic, *, short=False):
        text = atlas.render()
        page = text.encode("utf-8")
        expected = text[:4096].encode("utf-8") if short else page[:4096]
        real_open = io.open
        prefixes = []

        # Intercept both direct writes and exclusive staging file creation.
        def failing_open(file, mode="r", *args, **kwargs):
            stream = real_open(file, mode, *args, **kwargs)
            if "w" in mode or "x" in mode:
                original_write = stream.write

                def write(text):
                    if short:
                        count = original_write(text[:4096])
                        stream.flush()
                        prefixes.append(Path(file).read_bytes())
                        return count
                    prefix = text.encode("utf-8")[:4096]
                    stream.buffer.write(prefix)
                    stream.flush()
                    prefixes.append(prefix)
                    raise OSError("injected write failure")
                stream.write = write
            return stream

        for existing in (True, False):
            with self.subTest(existing=existing), TemporaryDirectory() as folder:
                root = Path(folder)
                path = root / "comparison atlas.html"
                if existing:
                    path.write_bytes(b"earlier edition")
                prefixes.clear()
                with patch("io.open", failing_open):
                    message = self.failed_output(path)
                self.assertEqual(prefixes, [expected])
                self.assertIn(str(path), message)
                self.assertIn(diagnostic, message)
                if short:
                    self.assertIn(f"4096 of {len(text)} characters", message)
                self.assertEqual(list(root.iterdir()), [path] if existing else [])
                if existing:
                    self.assertEqual(path.read_bytes(), b"earlier edition")
                atlas.main(["--output", str(path)])
                self.assertEqual(path.read_bytes(), page)
                self.assertEqual(list(root.iterdir()), [path])

    def test_stage_follows_parent_links_but_replaces_final_link(self):
        page = atlas.render().encode("utf-8")
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "real/inner").mkdir(parents=True)
            parent = root / "real/out"
            parent.mkdir()
            (root / "link").symlink_to("real/inner", target_is_directory=True)
            path = root / "link/../out/a.html"
            actual = parent / "a.html"
            actual.write_bytes(b"earlier edition")
            atlas.main(["--output", str(path)])
            self.assertEqual(actual.read_bytes(), page)
            self.assertEqual(list(parent.iterdir()), [actual])

            # A lexical collapse of link/.. now succeeds in the wrong directory.
            other = root / "out"
            other.mkdir()
            target = root / "target"
            actual.rename(target)
            target.write_bytes(b"keep this target")
            actual.symlink_to(target)
            with patch("os.replace", wraps=os.replace) as replace:
                atlas.main(["--output", str(path)])
            replace.assert_called_once()
            self.assertTrue(Path(replace.call_args.args[0]).parent.samefile(parent))
            self.assertFalse(actual.is_symlink())
            self.assertEqual(actual.read_bytes(), page)
            self.assertEqual(target.read_bytes(), b"keep this target")
            self.assertEqual(list(parent.iterdir()), [actual])
            self.assertEqual(list(other.iterdir()), [])

    def test_catalog_precedes_output_errors(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            path = root / "missing" / "atlas.html"
            fixture = root / "catalog.json"
            rows = json.loads((catalog.SOURCES / "catalog.json").read_text(encoding="utf-8"))
            rows[0]["grants"] = ["!beforeages(word)"]
            fixture.write_text(json.dumps(rows[:1]), encoding="utf-8")
            load = catalog.load
            with patch.object(catalog, "load", lambda: load(fixture)):
                message = self.failed_output(path)
            self.assertIn("catalog.json", message)
            self.assertIn("entry 1", message)
            self.assertIn("!beforeages(word) is not a direct grant of Arius", message)
            self.assertNotIn(str(path), message)
            self.assertEqual(list(root.iterdir()), [fixture])
            self.assertIn(str(path), self.failed_output(path))
            directory = root / "directory"
            directory.mkdir()
            self.assertIn(str(directory), self.failed_output(directory))
            self.assertTrue(directory.is_dir())
            self.assertCountEqual(root.iterdir(), [fixture, directory])


class AtlasAlignmentTests(unittest.TestCase):
    def test_grant_list_links_to_transcriptions_and_signed_proof(self):
        page = atlas.render()
        # Scope the wiring checks to the list. Proofs already have disclosures.
        rows = page.partition("of Object.entries(doc.grants)) {")[2].partition(
            'select.addEventListener("change", update)')[0]
        with self.subTest(control="transcriptions"):
            self.assertIn("transcriptions(row, doc.passages[literal] || [], context)", rows)
        with self.subTest(control="question"):
            self.assertIn('add(row, "button", "Ask " + formula)', rows)
            self.assertIn('ask.setAttribute("aria-label"', rows)
            self.assertIn('ask.addEventListener("click"', rows)
            self.assertIn('const denied = literal.startsWith("!")', rows)
            self.assertIn('const formula = denied ? literal.slice(1) : literal', rows)
            self.assertIn('const sign = denied ? "Denial" : "Affirmation"', rows)
            self.assertIn("choice.selectedIndex = formulaIndex.get(formula)", rows)
            self.assertIn("compare()", rows)
            self.assertIn('document.getElementById("proof" + index + sign)', rows)
            self.assertIn("proof.open = true", rows)
            self.assertIn('proof.querySelector("summary").focus()', rows)

        data = snapshot(page)
        formulas = {q["label"] for q in data["questions"] if q.get("formula") == q["label"]}
        for key, doc in data["documents"].items():
            for literal in doc["grants"]:
                self.assertIn(literal.removeprefix("!"), formulas, (key, literal))
                for passage in doc["passages"].get(literal, []):
                    self.assertEqual(passage["document"], key)
                    self.assertIn(literal, passage["grants"])
        nicaea = data["documents"]["325"]
        self.assertEqual(nicaea["statuses"]["created(word)"], "OPPOSED")
        self.assertEqual([p["id"] for p in nicaea["passages"]["!created(word)"]],
                         ["nicaea-son", "nicaea-latin"])
        chalcedon = data["documents"]["451"]
        self.assertEqual(chalcedon["grants"]["union"], chalcedon["grants"]["!fusion"])
        self.assertNotIn("union", chalcedon["passages"])

    def test_mixed_proof_and_shared_excerpt(self):
        page = atlas.render()
        doc = snapshot(page)["documents"]["451"]
        self.assertIn("coverage", doc)
        self.assertEqual(doc["proofs"]["united"]["premises"], ["union", "!fusion", "!divided"])
        self.assertEqual(doc["coverage"]["united"], {"covered": 2, "total": 3})
        self.assertEqual(doc["coverage"]["union"], {"covered": 0, "total": 1})
        for leaf in ("!fusion", "!divided"):
            self.assertEqual([p["id"] for p in doc["passages"][leaf]], ["chalcedon-natures"])
            self.assertEqual(doc["coverage"][leaf], {"covered": 1, "total": 1})
        self.assertIn("Show uncovered leaves only", page)
        self.assertIn('filter.type = "checkbox"', page)
        self.assertIn('filter.setAttribute("aria-label", title + " · " + context)', page)
        self.assertIn('summary.setAttribute("aria-label", title + " · " + context)', page)

    def test_two_witnesses_one_denial_and_absent_proof(self):
        docs = snapshot(atlas.render())["documents"]
        doc = docs["325"]
        self.assertIn("coverage", doc)
        self.assertEqual(doc["coverage"]["!created(word)"], {"covered": 1, "total": 1})
        self.assertEqual([p["id"] for p in doc["passages"]["!created(word)"]],
                         ["nicaea-son", "nicaea-latin"])
        self.assertNotIn("created(word)", doc["coverage"])
        self.assertEqual(docs["431"]["coverage"]["theotokos(mary)"], {"covered": 0, "total": 3})
        for key, doc in docs.items():
            self.assertEqual(doc["coverage"].keys(), doc["proofs"].keys(), key)
        with patch.object(catalog, "load", side_effect=FileNotFoundError("catalog.json")):
            with self.assertRaises(FileNotFoundError):
                atlas.render()
