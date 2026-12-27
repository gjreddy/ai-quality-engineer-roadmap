"""Test the judge before you trust it.

A judge is a classifier, so score it like one, against human labels.
Here "positive" means "this answer is BAD", so:
  TPR = share of bad answers the judge catches
  TNR = share of good answers the judge leaves alone
"""
import csv
from pathlib import Path
from typing import Callable, Dict, List

DATA = Path(__file__).with_name("labels.csv")


def load(split: str) -> List[Dict[str, str]]:
    with DATA.open(newline="") as f:
        return [r for r in csv.DictReader(f) if r["split"] == split]


def judge_v1(answer: str) -> str:
    """Too trusting: only flags answers that sound unsure."""
    return "fail" if "not sure" in answer.lower() else "pass"


def judge_v2(answer: str) -> str:
    """Revised after reading v1's mistakes on the DEV split."""
    text = answer.lower()
    bad = ("not sure", "guarantee", "always", "60 days", "any time")
    return "fail" if any(b in text for b in bad) else "pass"


def score(judge: Callable[[str], str], rows: List[Dict[str, str]]) -> Dict[str, float]:
    bad = [r for r in rows if r["human"] == "fail"]
    good = [r for r in rows if r["human"] == "pass"]
    if not bad or not good:
        raise ValueError("need both good and bad examples")
    hits = [judge(r["answer"]) == r["human"] for r in rows]
    return {"accuracy": sum(hits) / len(rows),
            "tpr": sum(judge(r["answer"]) == "fail" for r in bad) / len(bad),
            "tnr": sum(judge(r["answer"]) == "pass" for r in good) / len(good)}


def corrected_fail_rate(observed: float, tpr: float, tnr: float) -> float:
    """Estimate the true failure rate from what an imperfect judge reports."""
    if tpr + tnr <= 1:
        raise ValueError("judge is no better than chance")
    return min(1.0, max(0.0, (observed + tnr - 1) / (tpr + tnr - 1)))


if __name__ == "__main__":
    for split in ("dev", "test"):
        for judge in (judge_v1, judge_v2):
            s = score(judge, load(split))
            print(f"{split:<5}{judge.__name__:<10}accuracy={s['accuracy']:.2f}  "
                  f"TPR={s['tpr']:.2f}  TNR={s['tnr']:.2f}")
    print("\nIf a judge with TPR 0.80 and TNR 0.90 flags 24% of traffic, "
          f"the true failure rate is about {corrected_fail_rate(.24, .8, .9):.0%}.")
