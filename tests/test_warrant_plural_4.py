"""Which assent could precede the completion of making in Genesis Rabbah 8.4–5?"""
import unittest

from casaubon import plurals


class ConsultationTests(unittest.TestCase):
    def test_binding_decision_can_leave_debate_open(self):
        orders = getattr(plurals, "consultation_orders", None)
        self.assertTrue(callable(orders), "consultation_orders")
        try:
            binding = orders("binding")
        except ValueError:
            self.fail("consultation_orders must accept a binding decision with dissent")

        individual = orders("individual")
        self.assertEqual(binding, individual)
        # Tuple positions are C, M, N, S.
        early = (0, 2, 3, 1)  # C < S < M < N
        self.assertIn(early, binding)
        self.assertIn(early, individual)
        self.assertNotIn(early, orders("closing"))
        relaxed = orders("closing", completed_before_announcement=False)
        self.assertEqual({row for row in relaxed if row.prior_assent},
                         {(0, 3, 1, 2)})  # C < N < S < M

        scene = plurals.readings()["Genesis Rabbah 8.4–5"]
        self.assertEqual({k: v for k, v in scene.relations.items() if v},
                         {"consults": {("God", "angels")}})

    def test_assent_and_completion(self):
        scene = plurals.readings()["Genesis Rabbah 8.4–5"]
        self.assertEqual(scene.vertices, ("God", "angels"))
        self.assertEqual({k: v for k, v in scene.relations.items() if v},
                         {"consults": {("God", "angels")}})
        self.assertEqual(plurals.assess_need(scene), {})

        orders = getattr(plurals, "consultation_orders", None)
        self.assertTrue(callable(orders), "consultation_orders")
        # Ranks in the order C, M, N, S. Silence leaves S unassigned.
        baseline = orders()
        self.assertEqual(baseline, {(0, 1, 2, None), (0, 0, 1, None), (1, 0, 2, None)})
        self.assertTrue(all(row.prior_assent is None for row in baseline))
        self.assertEqual(orders(prior_counsel=True), {(0, 1, 2, None)})

        closing = orders("closing")
        self.assertEqual(closing, {(0, 1, 2, 3), (0, 0, 1, 2), (1, 0, 2, 3)})
        self.assertTrue(all(row.prior_assent is False for row in closing))

        def prior(rows):
            return {row for row in rows if row.prior_assent}

        individual = orders("individual")
        self.assertEqual(len(individual), 11)
        self.assertTrue(all(row.onset < row.assent for row in individual))
        self.assertEqual(prior(individual), {(0, 2, 3, 1)})  # C < S < M < N
        self.assertIn((0, 1, 2, 1), individual)  # Assent at completion is too late.
        relaxed = orders("closing", completed_before_announcement=False)
        self.assertEqual(prior(relaxed), {(0, 3, 1, 2)})  # C < N < S < M
        with self.assertRaises(ValueError):
            orders("refusal")
