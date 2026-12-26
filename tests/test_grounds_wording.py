"""Check the wording and the change of grounds in the Gregory study."""
import unittest
from xml.etree import ElementTree

from casaubon import catalog, dialogue, patristics
from casaubon.corpus import RULES
from casaubon.registry import DOCS, ROOT
from casaubon.standpoints import Reader, compare


P = "suffered(word,human)"
D = "suffered(word,divine)"
K = "crucified(word,human)"


class GregoryGroundsTests(unittest.TestCase):
    def setUp(self):
        path = ROOT / "docs/studies/12-gregory.md"
        self.assertTrue(path.is_file())
        self.study = path.read_text(encoding="utf-8")

    def test_capacity_and_sufferer(self):
        study = self.study
        entry, = (p for p in catalog.load() if p.id == "gregory-passion")
        self.assertEqual(entry.document, "Gregory101")
        self.assertEqual(entry.excerpt, "παθητὸν σαρκί, ἀπαθῆ θεότητι")
        self.assertEqual(entry.grants, (P, "!" + D))
        for detail in (entry.id, entry.excerpt, entry.gloss, entry.locator):
            self.assertIn(detail, study)
        cyril, = (p for p in catalog.load() if p.id == "cyril-cross")
        self.assertEqual(cyril.document, "Cyril12")
        self.assertEqual(cyril.grants, (P, K))
        self.assertIn(cyril.excerpt.partition(",")[0], study)
        for key, section, phrase in (
            ("oration-30", "1", "θεῷ παθητῷ κατὰ τῆς ἁμαρτίας"),
            ("oration-30", "5", "τοῖς τοῦ ἀπαθοῦς πάθεσιν"),
            ("oration-30", "6", "ἐξ ὧν ἔπαθεν"),
            ("oration-30", "16", "περὶ τὸ πάσχον"),
            ("oration-29", "20", "προσπήγνυται"),
        ):
            self.assertNotIn(key, DOCS)
            self.assertIn(phrase, dict(patristics.read_edition(key)[2])[section])
            self.assertIn(phrase, study)
        xml = ElementTree.parse(ROOT / "sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml")
        notes = xml.findall(".//{*}div[@subtype='chapter'][@n='1']//{*}note[@type='footnote']")
        note, = (" ".join(n.itertext()) for n in notes if "θεῷ παθητῷ" in (n.text or ""))
        self.assertIn("though the Divine Person was so subjected", " ".join(note.split()))
        self.assertIn("Mason’s footnote", study)

    def test_reduced_dialogue(self):
        block = self.study.partition("## Who suffered?")[2].partition("```dialogue\n")[2]
        self.assertTrue(block)
        moves = block.partition("```")[0].splitlines()
        fixed = ("mind(word)", "requires(intellect)", "theotokos(mary)")
        for prefix in ([], ["Voice + " + g for g in fixed]):
            session = dialogue.run(prefix + moves, quiet=True)
            self.assertEqual([s[2:4] for s in session.samples[len(prefix):]], [
                ("!" + D, "open"), (P, "open"), (D, "opposed"),
                (K, "open"), (P, "supported"),
            ])

    def test_independent_premise_and_common_grounds(self):
        letter = set(DOCS["Gregory101"].claims)
        retained = {"mind(word)", "requires(intellect)", "theotokos(mary)"}
        self.assertEqual(letter, retained | {P, "!" + D})
        trial = letter - {P}
        cyril = Reader(DOCS["Cyril12"].claims, RULES)
        council = Reader(DOCS["553"].claims, RULES)
        rows = self.study.partition("| Reading | Human suffering |")[2].splitlines()[2:6]
        self.assertEqual(len(rows), 4)
        cases = (
            (letter, "supported", "opposed", "supported", "open"),
            (retained, "open", "open", "open", "open"),
            (trial, "open", "opposed", "open", "open"),
            (trial | {K}, "supported", "opposed", "supported", "supported"),
        )
        for row, (grants, *expected) in zip(rows, cases, strict=True):
            with self.subTest(grants=grants):
                self.assertEqual(row.strip("| ").split(" | ")[1:],
                                 [verdict.upper() for verdict in expected])
                reader = Reader(grants, RULES)
                known = dialogue.close(local=dict.fromkeys(grants, "trial"))
                self.assertEqual(reader.closure(), known.keys())
                self.assertEqual([
                    dialogue.status(known, P), dialogue.status(known, D),
                    compare(reader, cyril, P)["shared"], compare(reader, council, P)["shared"],
                ], expected)
                self.assertIn(P, Reader(grants | council.grants, RULES).closure())
                if P in known:
                    self.assertEqual([p.claim for p in known[P].premises],
                                     [] if P in grants else [K])
        restricted = Reader(trial | {K}, RULES.keys() - {"cross"})
        for partner in (cyril, council):
            self.assertEqual(compare(restricted, partner, P),
                             dict(editor="supported", left="open", right="supported", shared="open"))
        self.assertEqual(Reader(trial | {K}, RULES).closure(),
                         Reader(letter | {K}, RULES).closure())
