"""What does matching the contributors to a composite recover?"""
from pathlib import Path
import unittest


class FirstVehicleTests(unittest.TestCase):
    def test_component_round_trips(self):
        from casaubon import plurals

        images = getattr(plurals, "component_images", None)
        self.assertTrue(callable(images))
        records = plurals.contributions()
        flight = records["Flight 68–72"]
        report = records["Proclus via Domaradzki"]
        roles = {"God": "Demiurge", "powers": "young gods",
                 "formation": "reported formation", "composite human": "living being"}
        names = roles | {"rational part": "rational soul",
                         "mortal part": "perishable constituents"}
        back = {value: key for key, value in names.items()}
        self.assertEqual(images(flight, report, roles), {
            "rational part": {"rational soul", "first vehicle"},
            "mortal part": {"perishable constituents"}})
        incompatible = names | {"rational part": "perishable constituents"}
        self.assertEqual(images(flight, report, incompatible)["rational part"], set())

        forward = images(flight, report, names)
        reverse = images(report, flight, back)
        self.assertEqual(forward, {"rational part": {"rational soul"},
                                   "mortal part": {"perishable constituents"}})
        self.assertEqual(reverse, {"rational soul": {"rational part"},
                                   "first vehicle": {"rational part"},
                                   "perishable constituents": {"mortal part"}})
        f = roles | {part: image for part, (image,) in forward.items()}
        g = {v: k for k, v in roles.items()} | {
            part: image for part, (image,) in reverse.items()}
        self.assertEqual({x: g[f[x]] for x in f}, {x: x for row in flight for x in row})
        self.assertEqual({x: f[g[x]] for x in g},
                         {x: x for row in report for x in row} | {"first vehicle": "rational soul"})

        extra = plurals.Contribution("young gods", "reported formation",
                                     "first vehicle", "living being")
        shared = report | {extra}
        self.assertEqual(images(flight, shared, names), forward)
        self.assertEqual(images(shared, flight, back), reverse | {"first vehicle": set()})
        # A common product must also match the occasion and the whole.
        powers = next(row for row in flight if row.actor == "powers")
        common = powers._replace(component="rational part")
        for row in (common._replace(occasion="later"), common._replace(whole="another")):
            self.assertFalse(images(shared, flight | {row}, back)["first vehicle"])
        self.assertEqual(images(shared, flight | {common}, back), reverse)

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
