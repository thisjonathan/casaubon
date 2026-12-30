"""What does matching the contributors to a composite recover?"""
from pathlib import Path
import unittest


class FirstVehicleTests(unittest.TestCase):
    def test_product_correspondence_in_first_vehicle_section(self):
        path = Path(__file__).resolve().parents[1] / "docs/history/divine-plurals.md"
        self.assertTrue(path.is_file())
        section = path.read_text(encoding="utf-8").partition(
            "### Who supplied the first vehicle?")[2].split("\n##", 1)[0]
        prose = " ".join(section.split())
        for phrase in ("either the rational soul or the first vehicle",
                       "both must go back to the rational part",
                       "no recorded component in *Flight* has both makers"):
            self.assertIn(phrase, prose)

    def test_contribution_maps(self):
        from casaubon import explore, plurals

        contributions = getattr(plurals, "contributions", None)
        model = getattr(explore, "Model", None)
        search = getattr(explore, "enumerate_homomorphisms", None)
        for interface in (contributions, model, search):
            self.assertTrue(callable(interface))

        records = contributions()
        flight = records["Flight 68–72"]
        report = records["Proclus via Domaradzki"]
        shared = report | {("young gods", "reported formation", "first vehicle", "living being")}
        roles = {"God": "Demiurge", "powers": "young gods",
                 "formation": "reported formation", "composite human": "living being"}
        forward = roles | {"rational part": "rational soul",
                           "mortal part": "perishable constituents"}
        back = {v: k for k, v in forward.items()}
        reverse = back | {"first vehicle": "rational part"}

        def check(source, target, names, bound, expected):
            # Each column of the contribution relation has its own sort.
            def build(rows, constants):
                columns = ("actor", "occasion", "component", "whole")
                sorts = {value: kind for row in rows for kind, value in zip(columns, row, strict=True)}
                return model(tuple(sorted(sorts)), {"contributes": rows}, constants), sorts

            left, a = build(source, {key: key for key in names})
            right, b = build(target, names)
            result = search(left, right, sorts=(a, b), limit=bound)
            self.assertEqual(result.steps, bound)
            self.assertFalse(result.truncated)
            self.assertCountEqual(result.maps, expected)

        check(flight, report, roles, 36, [forward, forward | {"rational part": "first vehicle"}])
        for rows, returns in ((report, [reverse]), (shared, [])):
            with self.subTest(shared=rows == shared):
                check(flight, rows, forward, 36, [forward])
                check(rows, flight, back, 32, returns)
