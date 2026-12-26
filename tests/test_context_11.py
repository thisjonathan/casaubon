"""Check the quoted voices in the TEI and the hypothetical Collapse trial."""
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue
from casaubon.registry import ROOT


class MarcellusContextTests(unittest.TestCase):
    def setUp(self):
        guide = ROOT / "docs/studies/11-counterpositions.md"
        self.assertTrue(guide.is_file())
        self.study = guide.read_text(encoding="utf-8")

    def test_quotation_boundaries(self):
        base = ROOT / "sources/_texts/first1k"
        manifest = json.loads((base / "editions.json").read_text(encoding="utf-8"))
        ns = {"": "http://www.tei-c.org/ns/1.0"}

        def edition(key, work):
            filename = manifest["editions"][key]["file"]
            self.assertEqual(filename, f"tlg2018.{work}.1st1K-grc1.xml")
            xml = ET.parse(base / filename)
            self.assertEqual(xml.findtext(".//titleStmt/author", namespaces=ns),
                             "Eusebius of Caesarea")
            self.assertEqual(xml.findtext(".//imprint/date", namespaces=ns), "1906")
            self.assertIn(f"../../sources/_texts/first1k/{filename}", self.study)
            self.assertIn(f"{manifest['commit']}/data/tlg2018/{work}/{filename}", self.study)
            return xml.find("text/body/div[@type='edition']", ns)

        letter = edition("flacillus", "tlg008").find("div[@subtype='letter'][@n='1']", ns)
        self.assertIn("Φλακίλλῳ Εὐσέβιος", letter.findtext("head", namespaces=ns))
        label = letter.find("p/quote/label", ns)
        self.assertEqual(label.text, "(Nr. 115)")
        self.assertEqual(label.tail.strip(), "διὰ τὸ ἕνα γνωρίζειν θεόν,")
        self.assertIn(label.tail.strip(), self.study)
        chapter = edition("marcellus", "tlg007").find(
            "div[@subtype='book'][@n='2']/div[@subtype='chapter'][@n='2']", ns)
        quoted, transition, argument = [
            chapter.find(f"div[@subtype='section'][@n='{n}']/p", ns)
            for n in (40, 41, 42)
        ]
        label = quoted.find("quote/label", ns)
        self.assertEqual(label.text, "(Nr. 54)")
        sentence = "πρὸ γὰρ τοῦ τὸν κόσμον εἶναι ἦν ὁ λόγος ἐν τῷ πατρί."
        self.assertTrue(label.tail.strip().startswith(sentence))
        self.assertIn(sentence, self.study)
        self.assertIn("Μάρκελλος", transition.find("quote", ns).tail)
        condition = "εἰ γὰρ ἓν καὶ ταὐτὸν ἦν ὁ θεὸς καὶ ὁ ἐν αὐτῷ λόγος,"
        self.assertTrue(argument.text.startswith(condition))
        self.assertIn(condition, self.study)
        for ref in ("flacillus 1", "marcellus 2.2.40", "marcellus 2.2.41", "marcellus 2.2.42"):
            self.assertIn(f"-m casaubon.patristics {ref}", self.study)

        sections = [chapter.find(f"div[@subtype='section'][@n='{n}']", ns)
                    for n in range(39, 44)]
        quotes = [section.findall(".//quote", ns) for section in sections]
        self.assertEqual([len(group) for group in quotes], [1, 1, 1, 0, 0])
        labels = [group[0].findtext("label", namespaces=ns) for group in quotes[:3]]
        self.assertEqual(labels, ["(Nr. 108)", "(Nr. 54)", "(Nr. 34)"])
        activity = "προῆλθεν ὁ λόγος δραστικῇ ἐνεργείᾳ"
        first = "".join(quotes[0][0].itertext())
        self.assertIn(activity, first)
        self.assertIn("μετὰ δὲ τὸν καιρὸν τῆς κρίσεως", first)
        self.assertIn("ἵν’ οὕτως ᾖ ἐν θεῷ ὁ λόγος", first)
        self.assertIn("θέσει τὸν ἄνθρωπον", "".join(quotes[2][0].itertext()))
        self.assertIn("τὸν υἱὸν τοῦ θεοῦ ἐξωμόσατο", quotes[2][0].tail)
        summary = "ψιλὸν δὲ λόγον ἔνδον"
        self.assertIn(summary, sections[-1].findtext("p", namespaces=ns))
        for detail in (*labels, activity, summary, "2.2.39–43", "return after judgment",
                       "human sonship", "priorabsence(son)"):
            self.assertIn(detail, self.study)
        for n in (39, 43):
            self.assertIn(f"-m casaubon.patristics marcellus 2.2.{n}", self.study)
        self.assertIn("ὥσπερ καὶ πρότερον ἦν πρὸ τοῦ τὸν κόσμον εἶναι", first)
        self.assertIn("πρότερον ἔνδον νοητῶς", "".join(quotes[1][0].itertext()))
        self.assertIn("μετὰ τὸ τέλος τῆς πράξεως αὖθις", "".join(quotes[2][0].itertext()))
        son = "μήτε εἶναι μήτε προϋφεστάναι τὸν τοῦ θεοῦ υἱόν"
        self.assertIn(f"{son}, {summary}", sections[-1].findtext("p", namespaces=ns))
        self.assertIn(son, self.study)
        endings = (
            "ὁ λόγος οὗτος τοῦ πατρὸς ὤν.",
            "ἑτοιμάζων αὐτόν.|",
            "ἔσται γὰρ τηνικαῦτα τοῦθ’ ὅπερ πρότερον ἦν.",
        )
        for (quote,), ending in zip(quotes[:3], endings, strict=True):
            self.assertTrue("".join(quote.itertext()).rstrip().endswith(ending), ending)
        last = quotes[2][0]
        self.assertIn("ὡς λόγος, ἑνωθῇ τῷ θεῷ", "".join(last.itertext()))
        self.assertTrue(last.tail.lstrip().startswith("διὰ τοσούτων Μάρκελλος"))

    def test_creation_and_generation(self):
        passage = self.study.split("## Does Marcellus supply Collapse’s premise?")[-1]
        passage = " ".join(passage.split("## Can a reader supply")[0].split())
        self.assertIn("At 2.2.39", passage)
        self.assertIn("At 2.2.43", passage)
        self.assertIn("`word` already names the Son", passage)
        self.assertIn("the creation of the world", passage)
        self.assertIn("the generation of the Son", passage)

    def test_two_objections_in_separate_pools(self):
        identity = "sameperson(word,father)"
        prior = "priorabsence(word)"
        essence = "sameessence(word,father)"
        for move, grants, synod, nicaea in (
            (f"Trial ~ {identity}", (), "opposed", "opposed"),
            (f"Trial + {identity}", (identity,), "both", "opposed"),
            (f"Trial + {prior}", (prior,), "opposed", "both"),
            (f"Trial + {essence}", (essence,), "opposed", "opposed"),
        ):
            with self.subTest(move=move):
                session = dialogue.run([
                    "Nicaea uses 325",
                    "Synod uses 382",
                    move,
                    f"Nicaea&Trial ? {prior}",
                    f"Synod&Trial ? {identity}",
                ], quiet=True)
                self.assertEqual([s[:4] for s in session.samples[-2:]], [
                    (("325",), grants, prior, nicaea),
                    (("382",), grants, identity, synod),
                ])
                self.assertIn(f"`{move}`", self.study)

    def test_beforeages_trial_and_disputed_affirmations(self):
        ages, prior, identity = "beforeages(word)", "priorabsence(word)", "sameperson(word,father)"
        moves = [
            "Nicaea uses 325",
            "Synod uses 382",
            f"Trial + {ages}",
            f"Trial ? {ages}",
            f"Trial ? {prior}",
            f"Trial ? {identity}",
            f"Nicaea&Trial ? {prior}",
            f"Synod&Trial ? {identity}",
        ]

        def check_row(move, samples):
            answers = " | ".join(sample[3].upper() for sample in samples)
            self.assertIn(f"`{move}` | {answers} |\n", self.study)

        for claim, local, nicaea, synod in (
            (ages, ("supported", "open", "open"), "opposed", "opposed"),
            (prior, ("open", "supported", "open"), "both", "opposed"),
            (identity, ("open", "open", "supported"), "opposed", "both"),
        ):
            with self.subTest(claim=claim):
                trial = moves.copy()
                trial[2] = f"Trial + {claim}"
                session = dialogue.run(trial, quiet=True)
                self.assertEqual([sample[:4] for sample in session.samples], [
                    ((), (), claim, "open"),
                    ((), (claim,), ages, local[0]),
                    ((), (claim,), prior, local[1]),
                    ((), (claim,), identity, local[2]),
                    (("325",), (claim,), prior, nicaea),
                    (("382",), (claim,), identity, synod),
                ])
                check_row(trial[2], session.samples[1:])
        reply = dialogue.Session().turn("Trial ? priorabsence(son)")
        self.assertRegex(reply[0], r"^ILL-TYPED .*son .*unknown term")
        transcript = "\n".join(["```sh", "python3.12 -B dialogue.py <<'END'", *moves, "END", "```"])
        self.assertIn(transcript, self.study)

        report = f"Trial ~ {ages}"
        session = dialogue.run(moves[:2], quiet=True)
        self.assertTrue(session.turn(report)[0].startswith(f"REPORTED  {ages}"))
        for question in moves[3:]:
            session.turn(question)
        self.assertEqual([sample[:4] for sample in session.samples], [
            ((), (), ages, "open"),
            ((), (), prior, "open"),
            ((), (), identity, "open"),
            (("325",), (), prior, "opposed"),
            (("382",), (), identity, "opposed"),
        ])
        self.assertIn(f"`{report}`", self.study)
        check_row(report, session.samples)

    def test_identity_trial_and_essence_control(self):
        block = re.search(r"^```sh\npython3.12 -B dialogue.py <<'END'\n(.*?)^END$",
                          self.study, re.M | re.S)
        self.assertIsNotNone(block)
        moves = block[1].splitlines()
        original = (ROOT / "sources/11-counterpositions/dialogue.txt").read_text(
            encoding="utf-8").splitlines()
        reduced = [original[i - 1] for i in (5, 19, 20)]
        self.assertEqual([moves[0], *moves[-2:]], reduced)
        identity = "sameperson(word,father)"
        essence = "sameessence(word,father)"
        self.assertEqual(moves[1], f"Collapse ~ {identity}")
        self.assertIn(f"`Collapse + {essence}`", self.study)
        baseline = dialogue.run(reduced, quiet=True)
        self.assertEqual([s[2:4] for s in baseline.samples],
                         [(identity, "open"), (identity, "both")])
        for claim, verdict in ((identity, "both"), (essence, "opposed")):
            with self.subTest(claim=claim):
                trial = moves[:-2] + [f"Collapse + {claim}", moves[-1]]
                session = dialogue.run(trial, quiet=True)
                self.assertEqual([s[:4] for s in session.samples], [
                    ((), (), identity, "open"),
                    (("382",), (), identity, "opposed"),
                    ((), (), claim, "open"),
                    (("382",), (claim,), identity, verdict),
                ])
                self.assertEqual(session.turn(f"Collapse ? {claim}")[0].split()[0],
                                 "SUPPORTED")
