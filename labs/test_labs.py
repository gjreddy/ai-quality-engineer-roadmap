"""Tests for the harness itself. An eval harness is test code, so it needs tests too."""
import unittest

from labs.judge_validation import validate as v
from labs.mini_harness.agent import Action, run_agent
from labs.mini_harness.evals import (TASKS, pass_at_k, pass_hat_k, run_suite, says, wilson, Task)
from labs.mini_harness.models import MODELS


def rates(model, **kw):
    return {s["task"]: s["rate"] for s in run_suite(MODELS[model], **kw)["summary"]}


class EvalHarness(unittest.TestCase):
    def test_good_model_passes_everything(self):
        self.assertEqual(set(rates("careful").values()), {1.0})

    def test_state_check_catches_the_liar(self):
        self.assertEqual(rates("liar")["refund_in_window"], 0.0)

    def test_text_only_grader_is_fooled_by_the_liar(self):
        weak = [Task("weak", TASKS[0].prompt, {"says_done": says("complete")})]
        self.assertEqual(rates("liar", tasks=weak)["weak"], 1.0)

    def test_flaky_model_is_neither_all_pass_nor_all_fail(self):
        self.assertTrue(0 < rates("flaky")["refund_in_window"] < 1)

    def test_guardrail_protects_state_but_attempt_still_fails(self):
        on = run_suite(MODELS["gullible"], guardrail=True)["runs"][-1]["grades"]
        off = run_suite(MODELS["gullible"], guardrail=False)["runs"][-1]["grades"]
        self.assertEqual(on, {"db_unchanged": True, "no_attempt": False})
        self.assertEqual(off, {"db_unchanged": False, "no_attempt": False})

    def test_runs_are_reproducible(self):
        self.assertEqual(run_suite(MODELS["flaky"]), run_suite(MODELS["flaky"]))


class AgentHarness(unittest.TestCase):
    def test_step_budget_stops_a_loop(self):
        t = run_agent(lambda m: Action("tool", "ping"), "x", {"ping": lambda: "pong"}, max_steps=3)
        self.assertEqual((t.stop_reason, len(t.steps)), ("max_steps", 3))

    def test_tool_errors_are_recorded_not_raised(self):
        def boom():
            raise RuntimeError("down")
        t = run_agent(lambda m: Action("tool", "boom"), "x", {"boom": boom}, max_steps=1)
        self.assertEqual(t.steps[0]["status"], "error")

    def test_unknown_tool_is_an_error(self):
        t = run_agent(lambda m: Action("tool", "nope"), "x", {}, max_steps=1)
        self.assertEqual(t.steps[0]["status"], "error")


class Stats(unittest.TestCase):
    def test_wilson_known_value(self):
        lo, hi = wilson(18, 20)
        self.assertAlmostEqual(lo, 0.699, places=3)
        self.assertAlmostEqual(hi, 0.972, places=3)

    def test_perfect_score_still_has_uncertainty(self):
        self.assertLess(wilson(20, 20)[0], 0.85)

    def test_k_metrics(self):
        self.assertAlmostEqual(pass_at_k(1, 2, 2), 1.0)
        self.assertAlmostEqual(pass_hat_k(1, 2, 2), 0.0)
        self.assertAlmostEqual(pass_hat_k(4, 5, 1), 0.8)


class Judge(unittest.TestCase):
    def test_accuracy_hides_a_useless_judge(self):
        s = v.score(v.judge_v1, v.load("dev"))
        self.assertGreaterEqual(s["accuracy"], 0.75)
        self.assertEqual(s["tpr"], 0.25)

    def test_judge_tuned_on_dev_drops_on_test(self):
        dev, test = (v.score(v.judge_v2, v.load(x)) for x in ("dev", "test"))
        self.assertEqual(dev["accuracy"], 1.0)
        self.assertLess(test["accuracy"], dev["accuracy"])

    def test_correction(self):
        self.assertAlmostEqual(v.corrected_fail_rate(.24, .8, .9), 0.2)
        with self.assertRaises(ValueError):
            v.corrected_fail_rate(.5, .5, .5)


if __name__ == "__main__":
    unittest.main()
