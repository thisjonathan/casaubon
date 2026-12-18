from fixture import Repo

from research_manager.store import parse


class Slice(Repo):
    def test_campaign_show_returns_original_definition(self):
        self.add()
        self.cli("run", "demo", "--max-calls", "1")
        before = self.db("SELECT * FROM campaigns")
        definition = parse(self.cli("campaign", "show", "demo"))
        self.assertEqual(definition, self.demo)
        self.assertEqual(self.db("SELECT * FROM campaigns"), before)
        definition["objective"] = "Try a different goal."
        self.add(definition, code=3)
        definition["id"] = "next"
        self.add(definition)
        self.assertEqual(parse(self.cli("campaign", "show", "next")), definition)
        self.cli("campaign", "show", "missing", code=3)
        self.db("UPDATE campaigns SET definition='{}' WHERE id='next'")
        self.cli("campaign", "show", "next", code=3)

    def test_demo(self):
        self.assertEqual(str(self.state), self.cli("init"))
        self.add()
        self.add()
        self.add(dict(self.demo, objective="Conflict"), code=3)
        (self.repo / "untracked").write_text("keep")
        self.cli("run", "demo")
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
        self.assertEqual(self.git("status", "--porcelain"), "?? untracked")
        self.assertEqual(self.show()["state"], "inbox")
        self.assertTrue(self.show()["digest"])
        self.assertTrue((self.state / "trees/1/README.md").is_file())
        args = ["decide", "T001", "accept", "--revision", "1", "--note", "keep"]
        self.cli(*args)
        self.cli(*args, code=3)
        self.assertEqual(self.show()["state"], "accepted")

    def test_invalid(self):
        self.assertRaises(ValueError, parse, '{"x":0,"x":1}')
        for d in [
            {"extra": 1},
            {"id": "../evil"},
            {"limits": {"jobs": True}},
            {"seeds": [dict(self.demo["seeds"][0], depends_on=["a"])]},
        ]:
            self.add(dict(self.demo, **d), code=2)
