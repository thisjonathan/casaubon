import unittest

from casaubon import timeline


class TimelineContractTests(unittest.TestCase):
    def test_supplement_reaches_only_its_owner_and_the_pool(self):
        _, record = timeline.trace(["B uses 2014"], "A&B", "count(personalwills,one)")

        events = timeline.evidence_history(record, kind="direct", side="query")

        self.assertCountEqual([event["speaker"] for event in events], ["B", "A&B"])
