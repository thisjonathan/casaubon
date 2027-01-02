"""Check the writing assignments and their preservation checks without a provider."""

import unittest
from pathlib import Path

from test_evidence import StubRepo

from research_manager import policy, prose, reading, verify, writing
from research_manager.fake import negative
from research_manager.store import PACKAGE, encode, parse


ARTICLE = "docs/research/witnesses.md"
SAMPLE = """# Two witnesses

A claim in [this study](study.md#evidence).

> One passage.

| Grant | Source |
| --- | --- |
| A | 553 |

```text
use none
```

~~~sh
python3 -m unittest
~~~

$$
a = b
$$
"""


class DirectEntries(unittest.TestCase):
    def test_linked_sections_are_found_without_the_linking_explanation(self):
        pages = {
            "README.md": "[Answer](docs/a.md#whos-speaking) [whole](docs/a.md)\n"
                         "```md\n[example](docs/a.md#false)\n```",
            "docs/note.md": "[context](a.md#old) [line](./a.md#L5-L7) [other](https://a.md)",
            "docs/a.md": "# A\n\n<a id=\"old\"></a>\n## Who’s speaking?\n"
                         "[again](#whos-speaking-1)\n## Who’s speaking?\n"
                         "[missing](#unknown) [guide](../README.md)\n",
        }
        routes = reading.incoming(pages)
        self.assertEqual(routes["README.md"][""], {"docs/a.md"})
        self.assertEqual(routes["docs/a.md"][""], {"README.md"})
        links = reading.destinations(pages["docs/a.md"], routes["docs/a.md"])
        self.assertEqual({row["fragment"]: row["line"] for row in links}, {
            "whos-speaking": 4, "whos-speaking-1": 6, "old": 3,
            "L5-L7": 5, "unknown": None,
        })

    def test_plan_covers_eligible_pages_once_without_widening_permissions(self):
        eligible = [ARTICLE, "docs/verification.md", "agda/README.md", "casaubon/README.md",
                    "sources/_texts/first1k/README.md", "sources/_editions/index.md"]
        excluded = ["sources/04-ephesus/README.md", "research_manager/README.md",
                    "docs/../README.md", "casaubon/reader.py", "README.md"]
        pages = dict.fromkeys(eligible + excluded, SAMPLE)
        pages["README.md"] = f"[Start here]({ARTICLE})"
        batch = writing.context_batch(pages)
        seeds = batch["seeds"]
        policy.validate_seeds(seeds, {"max_tasks": len(eligible)},
                              ["docs", "sources", "agda", "casaubon"])
        self.assertCountEqual([s["paths"][0] for s in seeds], eligible)
        for seed in seeds:
            path, = seed["paths"]
            task = dict(role="implement", seed=seed["key"], scope=encode([path]))
            self.assertEqual(prose.profile(task, [path]), prose.PREFIX + path)
            self.assertEqual(seed["priority"] == 100, path == ARTICLE)
            self.assertIsNone(prose.profile(task, [path, "README.md"]))
        for path in excluded:
            task = dict(role="implement", seed="edit_context_1", scope=encode([path]))
            self.assertIsNone(prose.profile(task, [path]))

    def test_explicit_heading_aliases_survive_the_editorial_check(self):
        alias = '<a id="earlier-name"></a>\n'
        self.assertNotEqual(prose.inventory(alias + SAMPLE), prose.inventory(SAMPLE))


class Programme(unittest.TestCase):
    def test_one_line_display_stops_before_the_next_paragraph(self):
        equation = r"$$R(F \cup G) = R(F) \cap R(G).$$"
        article = f"# Restrictions\n\n{equation}\n\nAn explanation.\n"
        blocks, _ = prose.inventory(article)
        self.assertEqual(blocks, ["# Restrictions", equation])
        with self.assertRaises(ValueError):
            prose.inventory(article.replace(".$$", "."))

    def test_scopes_and_order(self):
        seeds = writing.batch()["seeds"]
        policy.validate_seeds(seeds, {"max_tasks": len(seeds)}, ["docs"])
        pairs = {}
        for seed in seeds:
            path, = seed["paths"]
            self.assertEqual(seed["inputs"], [path])
            task = dict(seed=seed["key"], role="implement", scope=encode([path]), inputs="[]")
            checks = verify.pending(task, {"changed": [path]}, {"purpose": "work"})
            self.assertEqual(set(checks), {"replay", "verdicts", "tests", prose.PREFIX + path})
            prose.inventory((PACKAGE.parent / path).read_text())
            pairs.setdefault(path, []).append(seed)
        # This edition covers the original collection. Adding a new paper later
        # does not invalidate the batch already in a running campaign.
        self.assertEqual(sum(p.startswith("docs/studies/") for p in pairs), 14)
        self.assertEqual(sum(p.startswith("docs/research/") for p in pairs), 11)
        self.assertTrue({"docs/history.md", "docs/history/nicomedia.md",
                         "docs/language.md"} <= set(pairs))
        for first, second in pairs.values():
            self.assertFalse(first.get("depends_on"))
            self.assertEqual(second["depends_on"], [first["key"]])

    def test_ordinary_tasks_and_broader_scopes_keep_regression(self):
        task = dict(seed="edit_prose_a", role="implement", scope=encode([ARTICLE]), inputs="[]")
        for change, paths in [
            (dict(seed="other"), [ARTICLE]), (dict(seed=None), [ARTICLE]),
            (dict(scope=encode(["docs"])), [ARTICLE]),
            (dict(scope=encode(["README.md"])), ["README.md"]),
            (dict(scope=encode(["casaubon/a.py"])), ["casaubon/a.py"]),
            ({}, [ARTICLE, "tests/test_a.py"]),
        ]:
            self.assertIn("regression", verify.pending(
                dict(task, **change), {"changed": paths}, {"purpose": "work"}))

    def test_only_an_explicit_guide_assignment_can_edit_one_guide_as_prose(self):
        guide = "docs/research/README.md"

        def checks(path, seed="edit_guide_routes", scope=None):
            task = dict(seed=seed, role="implement", scope=encode(scope or [path]), inputs="[]")
            return verify.pending(task, {"changed": [path]}, {"purpose": "work"})

        for path in (guide, "docs/README.md", "docs/laws/Conversation.md",
                     "docs/glossary/theology.md", "docs/visualize.md"):
            self.assertEqual(set(checks(path)), {"tests", "replay", "verdicts", prose.PREFIX + path})
            prose.inventory((PACKAGE.parent / path).read_text())
        for path in (ARTICLE, "README.md", "docs/laws/Other.md", "docs/../README.md",
                     "docs/atlas.html", "docs/research/sub/README.md", "research_manager/README.md"):
            self.assertIn("regression", checks(path))
        self.assertIn("regression", checks(guide, seed="edit_prose_routes"))
        self.assertIn("regression", checks(guide, scope=["docs"]))
        self.assertIn("regression", checks(guide, scope=[guide, ARTICLE]))


class EditorialPasses(StubRepo):
    def setUp(self):
        super().setUp()
        self.paper = self.repo / ARTICLE
        self.paper.parent.mkdir(parents=True)
        self.paper.write_text(SAMPLE)
        (self.repo / "casaubon").mkdir()
        (self.repo / "casaubon/__init__.py").touch()
        (self.repo / "casaubon/__main__.py").write_text('print("OPEN")\n')
        (self.repo / "test_evidence.py").write_text(
            "import unittest\nfrom pathlib import Path\n"
            "class Paper(unittest.TestCase):\n"
            "    def test_source(self):\n"
            f"        self.assertIn('553', Path({ARTICLE!r}).read_text())\n"
        )
        (self.repo / "Makefile").write_text("test:\n\t$(PYTHON) -m unittest\n")
        self.git("add", ".")
        self.git("commit", "-qm", "paper")

    def test_preservation(self):
        base = {}
        def check():
            return prose.check(self.repo, ARTICLE, base)["status"]
        self.assertEqual(check(), "pass")
        for change in ("Two witnesses", "One passage.", "553", "use none",
                       "python3", "a = b", "#evidence"):
            with self.subTest(change=change):
                self.paper.write_text(SAMPLE.replace(change, "different"))
                self.assertEqual(check(), "fail")
        self.paper.write_text(SAMPLE.replace("A claim", "A more carefully argued claim"))
        self.assertEqual(check(), "pass")
        self.paper.unlink()
        self.assertEqual(check(), "fail")

    def test_guide_preserves_routes_through_verification(self):
        path = "docs/research/README.md"
        (self.repo / path).write_text(SAMPLE)
        self.git("add", path)
        self.git("commit", "-qm", "guide")
        first = dict(key="edit_guide_routes", role="implement", paths=[path],
                     question="Which study explains this example?", accept=["Keep every route."])
        self.launch(campaign=dict(self.patch, paths=["docs"], seeds=[first]),
                    write={path: SAMPLE.replace("#evidence", "#missing")})
        run = parse(self.cli("run", "demo", "--auto-verify", "--json"))
        self.assertFalse(run["integrated"])
        checks = self.show("T001")["packet"]["evidence"]["verification"]
        self.assertEqual(checks["candidate-" + prose.PREFIX + path]["status"], "fail")
        self.assertEqual((self.repo / path).read_text(), SAMPLE)

    def test_lost_evidence_requests_an_editorial_correction(self):
        self.check_lost_evidence()

    def test_recovered_commit_still_requests_an_editorial_correction(self):
        self.check_lost_evidence(recover=True)

    def check_lost_evidence(self, recover=False):
        first = next(t for t in writing.batch()["seeds"] if t["paths"] == [ARTICLE])
        self.launch(campaign=dict(self.patch, paths=["docs"], seeds=[first]),
                    write={ARTICLE: SAMPLE.replace("One passage.", "Different words.")})
        if recover:
            proc = self.start("--auto-verify", inject="""
import sys
from research_manager import integrate
def fail(s, batch):
    raise integrate.Conflict(integrate.LEGACY_COMMIT_FAILURE)
integrate.combine = fail
""")
            self.assertEqual(proc.wait(timeout=30), 0)
        run = parse(self.cli("run", "demo", "--auto-verify", "--json"))
        self.assertFalse(run["integrated"])
        task = self.show("T001")
        self.assertEqual(task["reason"], "verification incomplete")
        checks = task["packet"]["evidence"]["verification"]
        self.assertEqual(checks["candidate-tests"]["status"], "pass")
        self.assertEqual(checks["candidate-" + prose.PREFIX + ARTICLE]["status"], "fail")
        self.assertEqual(self.paper.read_text(), SAMPLE)
        self.cli("run", "demo", "--worker", "codex", "--auto-verify", "--auto-revise")
        note = self.show("T001")["decisions"][0]["note"]
        self.assertIn("Restore the original headings", note)

    def test_revisions_land_in_order_after_independent_reviews(self):
        first, second = [t for t in writing.batch()["seeds"] if t["paths"] == [ARTICLE]]
        (self.repo / "README.md").write_text(f"[Do not show this hint]({ARTICLE}#two-witnesses)")
        self.git("add", "README.md")
        self.git("commit", "-qm", "incoming link")
        self.add(dict(self.patch, paths=["docs"], seeds=[first, second], limits={"calls": 4}))
        middle = SAMPLE.replace("A claim", "An argument")
        final = middle.replace("An argument", "Two witnesses disagree")
        Path(self.env["FAKE"]).write_text(encode(dict(
            result=negative(), critic=dict(criteria_basis="human_judgment"),
            by_question={first["question"]: {ARTICLE: middle}, second["question"]: {ARTICLE: final}},
        )))
        run = parse(self.cli("run", "demo", "--worker", "codex", "--auto-verify",
                             "--avoid-overlap", "--rolling-head", "--json"))
        self.assertEqual(list(run["integrated"]), ["T001", "T002"])
        self.assertEqual(self.git("show", "HEAD~1:" + ARTICLE), middle.strip())
        self.assertEqual(self.paper.read_text(), final)
        for tid in run["integrated"]:
            checks = self.show(tid)["packet"]["evidence"]["verification"]
            for side in ("base-", "candidate-"):
                for name in ("replay", "tests", "verdicts", prose.PREFIX + ARTICLE):
                    self.assertEqual(checks[side + name]["status"], "pass")
        for attempt, seed in ((1, first), (2, first), (3, second), (4, second)):
            folder = self.state / f"evidence/{attempt}"
            prompt = (folder / "prompt").read_text()
            context = parse(prompt.splitlines()[-1])
            self.assertEqual(context["section_links"], [{"fragment": "two-witnesses", "line": 1}])
            self.assertNotIn("Do not show this hint", prompt)
            if attempt in (2, 4):
                self.assertEqual(context["inputs"], [ARTICLE])
                self.assertNotIn(seed["question"], prompt)
                for key in ("objective", "question", "criteria", "candidate_diff", "reproduction"):
                    self.assertNotIn(key, context)
                name = context["review_file"]
                self.assertFalse((Path(context["scratch_dir"]) / name).exists())
                review = (folder / name).read_bytes()
                receipt = parse((folder / "receipt").read_text())
                self.assertIn(name, receipt["files"])
                context = parse(review.decode().splitlines()[-1])
                self.assertIn("candidate_diff", context)
                self.assertIn("reproduction", context)
                self.assertEqual(context["allowed_edits"], [])
            self.assertEqual(context["question"], seed["question"])
            self.assertIn("dedicated editorial pass", context["objective"])
