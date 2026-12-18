"""Check the snapshot that reaches the browser."""
import json
from dataclasses import replace
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from casaubon.corpus import PREDS, RULES
from casaubon.dialogue import Session, TERM_SORT, close, flip, status, typed
from casaubon.registry import DOCS, ROOT


def snapshot(page):
    return json.loads(page.split('<script type="application/json" id="atlas">')[1]
                      .split('</script>')[0])


class AtlasTests(unittest.TestCase):
    def test_opening_comparison(self):
        with TemporaryDirectory(dir=ROOT) as folder:
            path = Path(folder) / "source comparison.html"
            result = subprocess.run(
                [sys.executable, "-B", "-m", "casaubon.atlas", "--output", str(path)],
                cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            data = snapshot(path.read_text(encoding="utf-8"))
        self.assertEqual(data["start"], ["431", "Nestorius"])
        first = data["questions"][0]
        self.assertEqual(first["formula"], "suffered(word,human)")
        left, right = (data["documents"][key] for key in data["start"])
        self.assertEqual(left["statuses"][first["formula"]], "SUPPORTED")
        self.assertEqual(right["statuses"][first["formula"]], "OPEN")
        proof = left["proofs"][first["formula"]]
        self.assertEqual(proof["premises"], ["sameperson(child,word)", "suffered(child,human)"])
        self.assertIn("Cyril II, suffering", left["proofs"]["suffered(child,human)"]["origin"])
        self.assertEqual({rule["name"] for rule in data["rules"][first["formula"]]},
                         {"passion", "cross"})

    def test_all_single_document_results(self):
        from casaubon.atlas import render
        data = snapshot(render())
        self.assertEqual(set(data["documents"]), set(DOCS))
        formulas = set()
        for q in data["questions"]:
            if "error" in q:
                continue
            p = typed(q["formula"])
            formulas.add(p)
            self.assertEqual(q["opposite"], flip(p))
            head, _, body = p.partition("(")
            terms = body[:-1].split(",") if body else []
            self.assertEqual([a["term"] for a in q["arguments"]], terms)
            self.assertEqual([a["actual"] for a in q["arguments"]], [TERM_SORT[t] for t in terms])
            self.assertEqual(tuple(a["expected"] for a in q["arguments"]), PREDS[head])
        for key, source in DOCS.items():
            with self.subTest(document=key):
                doc = data["documents"][key]
                self.assertEqual(doc["grants"], source.claims)
                self.assertEqual(doc["url"], source.url)
                known = close([key])
                self.assertTrue({p.lstrip("!") for p in known} <= formulas)
                self.assertEqual(doc["statuses"], {p: status(known, p).upper() for p in formulas})
                self.assertEqual(set(doc["proofs"]), set(known))
                for p, proof in known.items():
                    self.assertEqual(doc["proofs"][p], {
                        "kind": "Direct grant" if p in source.claims else "Derived",
                        "origin": proof.origin,
                        "premises": [child.claim for child in proof.premises]})
        self.assertEqual(set(data["rules"]), {r.conclusion for r in RULES.values()})
        for p, rows in data["rules"].items():
            self.assertEqual(rows, [
                dict(name=name, reason=r.reason, premises=list(r.premises))
                for name, r in RULES.items() if r.conclusion == p])

    def test_readings_and_errors_against_session(self):
        from casaubon.atlas import render
        data = snapshot(render())
        questions = {q["label"]: q for q in data["questions"]}
        for key in ("431", "Nestorius", "787"):
            session = Session()
            session.turn("A uses " + key)
            doc = data["documents"][key]
            for text in ("God suffered", "suffered(icon,human)", "sameperson(icon,word)"):
                label = text + " · no reading" if text == "God suffered" else text
                q = questions[label]
                self.assertEqual(session.turn("A ? " + text), [q["error"] + "  " + q["message"]])
                self.assertNotIn("formula", q)
                self.assertNotIn(text, doc["statuses"])
            for sense in ("flesh", "divinity"):
                session.turn("A read suffering " + sense)
                p = questions["God suffered · " + sense]["formula"]
                self.assertEqual(session.turn("A ? God suffered")[0], doc["statuses"][p] + "  " + p)
        self.assertEqual(doc["statuses"]["honourreaches(icon,father)"], "OPEN")
        self.assertEqual(doc["statuses"]["permitted(latria,icon)"], "OPPOSED")

    def test_new_document_and_html_significant_data(self):
        from casaubon.atlas import render
        dangerous = '</ScRiPt><img src=x onerror="alert(1)"> & Ω'
        extra = replace(DOCS["431"], title=dangerous, claims={"union": dangerous})
        with patch.dict(DOCS, {"Trial": extra}):
            page = render()
        self.assertNotIn(dangerous, page)
        self.assertNotIn("innerHTML", page)
        doc = snapshot(page)["documents"]["Trial"]
        self.assertEqual(doc["title"], dangerous)
        self.assertEqual(doc["proofs"]["union"]["origin"], "Trial · " + dangerous)
