"""De decretis, decrees-grc §1.2 (Loeschke and Heinemann, 1918).

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Whitespace collapses.
The query drops accents and the greater-than sign retained in the reading.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-grc1.xml
"""

import unittest

from casaubon import patristics


class DecreesGreekRecallTests(unittest.TestCase):
    def test_literal_separator_counts_toward_phrase_width(self):
        section = dict(edition="decrees-grc", reference="1.2")
        text = patristics.read_edition("decrees-grc")[2]["1.2"]
        self.assertEqual((text[9:10], text[10:12], text[12:15]), ("ὁ", " >", "τοῦ"))
        self.assertEqual(patristics.concordance("ο του", **section),
                         {"hits": [], "truncated": False})
        literal = patristics.concordance("ο >του", width=6, **section)
        hit, = literal["hits"]
        self.assertEqual((hit["start"], hit["end"], hit["context"]), (9, 15, "ὁ >τοῦ"))
        self.assertEqual(patristics.concordance("ο του", whole_words=True, width=6, **section),
                         literal)
        with self.assertRaisesRegex(ValueError, "at least --width 6"):
            patristics.concordance("ο του", whole_words=True, width=5, **section)
