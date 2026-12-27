# 3. Evals

[Home](../README.md) · Previous: [Agent harness](02-agent-harness.md) · Next: [Eval harness](04-eval-harness.md)

An **eval** gives an AI system an input and applies grading logic to the result. It is the most important skill in this guide.

## 3.1 Vocabulary

| Term | Meaning |
|---|---|
| **Task** | One test: an input plus success criteria |
| **Trial** | One attempt at a task. Run several, because results vary |
| **Grader** | Logic that scores one aspect of a trial |
| **Transcript or trace** | The full record: messages, tool calls, results |
| **Outcome** | The final state of the world, such as a row in a database |
| **Suite** | A group of related tasks |

These follow Anthropic's [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), the best single article to read first.

## 3.2 Start with error analysis, not tools

Most weak eval projects start with a dashboard of generic scores. Start with real outputs instead.

1. **Collect** traces from real or realistic use.
2. **Read** them and write a short note on the first thing that went wrong in each.
3. **Group** the notes into failure types.
4. **Count** each type and rank by frequency and harm.
5. **Fix** the obvious ones. A broken prompt needs a fix, not a metric.
6. **Write evals** for failures that matter and could return.

Hamel Husain and Shreya Shankar suggest reviewing at least 100 traces, and continuing until new ones stop teaching you anything. Their [evals FAQ](https://hamel.dev/blog/posts/evals-faq/) is the best practical reference on this topic.

## 3.3 Build the dataset

| Source | Good for | Watch out for |
|---|---|---|
| Production traces | Realism | Privacy, consent, missing rare cases |
| Bug reports | Regression tests | Skews toward what users notice |
| Domain experts | Hard, meaningful cases | Slow to produce |
| Synthetic (AI-written) | Coverage and variety | Too clean, repetitive, copies model bias |
| Adversarial | Safety and abuse | Needs regular updates |

Rules that save pain:

- **Start small.** 20 to 50 real cases beat 1,000 generated ones.
- **Test both directions.** If you test that it searches when it should, also test that it does not search when it should not.
- **Make tasks clear.** Two experts should agree on pass or fail.
- **Prove each task is solvable** with a reference solution.
- **Version the data** and record where each case came from.
- **Keep a held-out set** you do not tune against.

## 3.4 Choose graders

Use the cheapest grader that gives a trustworthy answer.

| Grader | Use for | Weakness |
|---|---|---|
| **Code** | State checks, schemas, exact values, tool calls, limits | Can reject valid variations |
| **LLM judge** | Tone, faithfulness, completeness, open-ended answers | Varies, costs money, must be validated |
| **Human** | Ground truth, calibrating judges, high-stakes cases | Slow and expensive |

- **Prefer outcome over path.** Agents find valid routes you did not expect. Check exact steps only when the step itself matters, such as identity verification before a refund.
- **Prefer pass/fail over 1 to 5.** The line between a 3 and a 4 is rarely agreed on.
- **One question per judge.** Split "good answer" into "cites a real source", "answers the question", and so on.

## 3.5 LLM-as-a-judge, done properly

A judge is a classifier. Validate it like one.

1. An expert labels examples pass or fail, with a short reason.
2. Split into **train** (examples for the prompt), **dev** (to improve the judge) and **test** (touch once, at the end).
3. Write a narrow prompt: one criterion, clear definitions, a few examples.
4. Compare to human labels using **TPR** and **TNR**, not accuracy alone.
5. Read every disagreement. Sometimes the human label is the mistake.
6. Recheck when the model, prompt or product changes.

**Why not accuracy?** If 90% of answers are good, a judge that always says "pass" is 90% accurate and catches nothing.

> In this guide, "positive" means "bad output found". So TPR is the share of bad outputs caught, and TNR is the share of good outputs left alone. Always state your definition, because others flip it.

Known judge biases include favoring the first option, longer answers, and its own style ([Zheng et al.](https://arxiv.org/abs/2306.05685)). In pairwise tests, swap the order and check that the verdict holds. Also treat the text being judged as untrusted: it can contain instructions aimed at the judge.

**Try it:** `python3 -m labs.judge_validation.validate`

## 3.6 Metrics that mislead

- **Generic "helpfulness" or "hallucination" scores** that nobody checked against your product
- **Similarity scores** (BLEU, ROUGE, embedding similarity) used as proof of correctness. "Refund approved" and "refund not approved" look very similar
- **One blended score** that hides a drop in an important category
- **A 100% pass rate** on a capability eval, which usually means the tasks are too easy

## 3.7 Capability evals and regression evals

- **Capability:** can it do this hard thing yet? Expect a low score at first.
- **Regression:** does it still do what it did? Expect close to 100%.

When a capability eval stays high, move it into the regression suite.

## 3.8 Learn it free

[Evaluating AI Agents (DeepLearning.AI)](https://www.deeplearning.ai/courses/evaluating-ai-agents) · [Hugging Face evaluation guidebook](https://github.com/huggingface/evaluation-guidebook) · [Eugene Yan on LLM evaluators](https://eugeneyan.com/writing/llm-evaluators/) · [Who Validates the Validators?](https://arxiv.org/abs/2404.12272)

**Coming up:** Google and Kaggle's free [5-Day AI Evaluation Intensive](https://blog.google/innovation-and-ai/technology/developers-tools/kaggle-ai-evaluation-intensive-course-january-2027/) runs January 25 to 29, 2027. Registration was open when this page was reviewed.

## 3.9 Exercise

Take any AI assistant you use. Save 30 answers, do steps 1 to 4 of error analysis, and publish your ranked failure table. That table is a good first portfolio piece.
