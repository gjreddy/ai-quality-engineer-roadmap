"""python3 -m labs.mini_harness --model flaky --trials 20 --min-rate 0.9"""
import argparse
import json
import sys

from .evals import run_suite
from .models import MODELS

p = argparse.ArgumentParser(description="Run the mini eval suite.")
p.add_argument("--model", choices=sorted(MODELS), default="careful")
p.add_argument("--trials", type=int, default=20)
p.add_argument("-k", type=int, default=3)
p.add_argument("--no-guardrail", action="store_true", help="turn off the policy check")
p.add_argument("--min-rate", type=float, default=0.0, help="exit 1 if any task is below this")
p.add_argument("--out", help="write every trace to this JSON file")
a = p.parse_args()
if not 1 <= a.k <= a.trials:
    p.error("need 1 <= k <= trials")

report = run_suite(MODELS[a.model], a.trials, a.k, not a.no_guardrail)
print(f"{'task':<22}{'pass':>8}{'rate':>7}   {'95% CI':<14}{'pass@' + str(a.k):>7}{'pass^' + str(a.k):>8}")
for s in report["summary"]:
    lo, hi = s["ci95"]
    print(f"{s['task']:<22}{str(s['passes']) + '/' + str(s['trials']):>8}{s['rate']:>7.2f}   "
          f"{f'{lo:.2f} to {hi:.2f}':<14}{s['pass_at_k']:>7.2f}{s['pass_hat_k']:>8.2f}")
for r in report["runs"]:
    if not r["passed"]:
        bad = [n for n, ok in r["grades"].items() if not ok]
        print(f"\nfirst failure: {r['task']} seed={r['seed']} failed={bad}")
        print(f"  tools: {[(x['tool'], x['status']) for x in r['steps']]}\n  final: {r['final']}")
        break
if a.out:
    with open(a.out, "w") as f:
        json.dump(report, f, indent=2)
sys.exit(1 if any(s["rate"] < a.min_rate for s in report["summary"]) else 0)
