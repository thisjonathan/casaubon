"""Check local publication and replay trial inputs independently of the browser."""
from contextlib import redirect_stderr
import io
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from casaubon import atlas, dialogue
from casaubon.corpus import RULES
from tests.test_atlas import snapshot


class AtlasLocalTests(unittest.TestCase):
    def test_failed_stream_setup_and_partial_write(self):
        page = atlas.render().encode("utf-8")
        real_open = io.open

        def faulty_open(name, mode="r", *args, **kwargs):
            stream = real_open(name, mode, *args, **kwargs)
            if "x" not in mode and "w" not in mode:
                return stream
            if fault == "setup":
                stream.close()
                raise OSError("injected setup failure")

            def write(text):
                stream.buffer.write(text.encode("utf-8")[:4096])
                stream.flush()
                prefixes.append(Path(name).read_bytes())
                raise OSError("injected write failure")

            stream.write = write
            return stream

        for fault in ("setup", "write"):
            for existing in (True, False):
                with self.subTest(fault=fault, existing=existing), TemporaryDirectory() as folder:
                    root = Path(folder)
                    path = root / "atlas.html"
                    if existing:
                        path.write_bytes(b"PRIOR")
                    prefixes = []
                    errors = io.StringIO()
                    args = ["--output", str(path)]
                    with patch("io.open", faulty_open), redirect_stderr(errors):
                        with self.assertRaises((SystemExit, OSError)) as status:
                            atlas.main(args)
                    if fault == "write":
                        self.assertEqual(prefixes, [page[:4096]])
                    self.assertEqual(list(root.iterdir()), [path] if existing else [])
                    if existing:
                        self.assertEqual(path.read_bytes(), b"PRIOR")
                    self.assertIsInstance(status.exception, SystemExit)
                    self.assertEqual(status.exception.code, 1)
                    self.assertEqual(len(errors.getvalue().splitlines()), 1)
                    self.assertIn(str(path), errors.getvalue())
                    self.assertIn(f"injected {fault} failure", errors.getvalue())
                    result = subprocess.run([sys.executable, "-B", "-m", "casaubon.atlas", *args],
                                            capture_output=True)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(path.read_bytes(), page)
                    self.assertEqual(list(root.iterdir()), [path])

    def test_stage_collision_preserves_other_writer(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            other = root / ".atlas-busy.tmp"
            other.write_bytes(b"in progress")
            with patch.object(atlas, "token_hex", return_value="busy"), redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as status:
                    atlas.main(["--output", str(root / "atlas.html")])
            self.assertEqual(status.exception.code, 1)
            self.assertEqual(list(root.iterdir()), [other])
            self.assertEqual(other.read_bytes(), b"in progress")

    def replay_trial(self, data, doc, grants):
        known = set(doc["grants"])
        for grant in grants:
            self.assertIn(grant, data["trial"]["choices"])
            known.add(grant)
        while True:
            before = len(known)
            for p, i in data["trial"]["steps"]:
                if known.issuperset(data["rules"][p][i]["premises"]):
                    known.add(p)
            if len(known) == before:
                return known

    def test_remove_one_hypothetical_grant(self):
        page = atlas.render()
        script = page.rpartition("<script>")[2]
        self.assertIn('add(item, "button", "Remove " + p)', script)
        self.assertIn("local.delete(p)", script)
        data = snapshot(page)
        doc = data["documents"]["Nestorius"]
        target = "suffered(word,human)"
        cross, denial = "crucified(word,human)", "!" + target
        pair = {cross, denial}
        for removed, expected in [
            (set(), {cross: "SUPPORTED", target: "BOTH"}),
            ({denial}, {cross: "SUPPORTED", target: "SUPPORTED"}),
            ({cross}, {target: "OPPOSED"}),
            (pair, {}),
        ]:
            with self.subTest(removed=removed):
                grants = pair - removed
                known = self.replay_trial(data, doc, grants)
                reference = dialogue.close(["Nestorius"], dict.fromkeys(grants, "trial"))
                self.assertEqual(known, set(reference))
                answers = {p: dialogue.status(known, p).upper() for p in doc["statuses"]}
                changes = {p: v for p, v in answers.items() if v != doc["statuses"][p]}
                self.assertEqual(changes, expected)
                self.assertEqual(doc["statuses"][target], "OPEN")
                self.assertEqual(doc["statuses"][cross], "OPEN")
                if cross in grants:
                    self.assertTrue(reference[target].origin.startswith("cross · "))
                    self.assertEqual(reference[target].premises, (reference[cross],))
                    self.assertEqual(reference[cross].origin, "trial")

    def test_trial_inputs_and_published_answers(self):
        page = atlas.render()
        data = snapshot(page)
        self.assertIn("trial", data)
        trial = data["trial"]
        atoms = sorted({q["formula"] for q in data["questions"] if "formula" in q})
        self.assertEqual(trial["choices"], [p for a in atoms for p in (a, "!" + a)])
        self.assertNotIn("suffered(icon,human)", trial["choices"])
        self.assertEqual([data["rules"][p][i]["name"] for p, i in trial["steps"]],
                         list(RULES))
        for key, doc in data["documents"].items():
            published = dialogue.close([key])
            self.assertEqual(doc["statuses"], {
                p: dialogue.status(published, p).upper() for p in atoms})
        for label in ("Hypothetical grant", "Changed answers", "Reset trial"):
            self.assertIn(label, page)

    def test_joint_premises_conflict_and_reset(self):
        data = snapshot(atlas.render())
        self.assertIn("trial", data)
        doc = data["documents"]["Nestorius"]
        target = "suffered(word,human)"
        identity, child = "sameperson(child,word)", "suffered(child,human)"
        for grants, expected in [
            ([identity], "OPEN"),
            ([identity, child], "SUPPORTED"),
            ([identity, child, "!" + target], "BOTH"),
            (["!" + target], "OPPOSED"),
            ([], "OPEN"),
        ]:
            with self.subTest(grants=grants):
                known = self.replay_trial(data, doc, grants)
                reference = dialogue.close(["Nestorius"], dict.fromkeys(grants, "trial"))
                self.assertEqual(known, set(reference))
                self.assertEqual(dialogue.status(known, target).upper(), expected)
                self.assertEqual(doc["statuses"][target], "OPEN")
                self.assertNotIn(identity, doc["grants"])
