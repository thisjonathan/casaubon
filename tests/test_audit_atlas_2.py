"""Check the comparison address against the choices shipped in the page."""
from html import unescape
import unittest
from urllib.parse import parse_qsl, quote, urlencode

from casaubon import atlas
from tests.test_atlas import snapshot


class AtlasAddressTests(unittest.TestCase):
    def test_published_comparison_round_trip(self):
        page = atlas.render()
        script = page.rpartition("<script>")[2]
        self.assertIn('window.addEventListener("hashchange", restore)', script,
                      "The atlas should follow changes to the published address")
        data = snapshot(page)
        labels = [q["label"] for q in data["questions"]]
        self.assertEqual(len(labels), len(set(labels)))
        docs = data["documents"]
        default = (labels[0], *data["start"])
        self.assertEqual(default, ("God suffered · flesh", "431", "Nestorius"))

        # Independent reference for the browser's three form fields.
        def read(fragment):
            pairs = parse_qsl(fragment.removeprefix("#"), keep_blank_values=True)
            fields = dict(pairs)
            if len(pairs) != 3 or fields.keys() != {"q", "left", "right"}:
                return default
            q, left, right = (fields[k] for k in ("q", "left", "right"))
            if q not in labels or left not in docs or right not in docs:
                return default
            return q, left, right

        example = "#q=created(word)&left=325&right=362"
        self.assertIn(example, unescape(page.partition("<script")[0]))
        q, left, right = read(example)
        self.assertEqual((q, left, right), ("created(word)", "325", "362"))
        self.assertEqual([docs[k]["statuses"][q] for k in (left, right)], ["OPPOSED", "OPEN"])
        for label in labels:
            fragment = "#" + urlencode(dict(q=label, left=left, right=right),
                                       quote_via=quote, safe="()")
            self.assertEqual(read(fragment), (label, left, right))
        self.assertEqual([row["label"] for row in data["questions"]
                          if row.get("formula") == "suffered(word,human)"],
                         [default[0], "suffered(word,human)"])
        for bad in ("", "#q=union", example + "&left=362", example + "&trial=union",
                    example.replace("325", "__proto__"), example.replace(q, "%ZZ")):
            self.assertEqual(read(bad), default)

        # The replay above checks the data contract. Check both directions
        # of the emitted browser wiring, including the grant shortcut.
        self.assertIn("new URLSearchParams(location.hash.slice(1))", script)
        self.assertIn("fields.getAll(name).length === 1", script)
        self.assertIn("Object.hasOwn(data.documents, key)", script)
        self.assertIn('q.label === fields.get("q")', script)
        self.assertIn('const keys = [fields.get("left"), fields.get("right")]', script)
        self.assertIn("return [0, ...data.start]", script)
        self.assertIn("const [left, right] = panels.map(p => encodeURIComponent(p.select.value))",
                      script)
        self.assertIn('location.hash = "q=" + encodeURIComponent(choice.value) + '
                      '"&left=" + left + "&right=" + right', script)
        self.assertIn("if (index !== renderedQuestion) compare(keys)", script)
        self.assertIn("panel.refresh(keys[i], false)", script)
        self.assertIn("if (!changed && !questionChanged) return", script)
        self.assertIn("if (changed) trial.clear()", script)
        self.assertIn('focused.scrollIntoView({block:"nearest"})', script)
        self.assertIn('choice.addEventListener("change", publish)', script)
        self.assertIn('select.addEventListener("change", publish)', script)
        shortcut = script.partition('ask.addEventListener("click"')[2].partition("proof.open")[0]
        self.assertIn("publish()", shortcut)
        self.assertIn('window.addEventListener("hashchange", restore);\nrestore();', script)
