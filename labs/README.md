# Labs

[Home](../README.md)

Two small labs that run offline with Python 3.9 or newer. There is nothing to install and no API key. Run all commands from the repository root.

The "models" are scripted fakes. That is deliberate: when you already know how each one fails, you can check that your eval harness notices.

## Lab 1: agent harness and eval harness

```bash
python3 -m labs.mini_harness --model flaky
```

| Model | Behavior | What you learn |
|---|---|---|
| `careful` | Follows policy | 20 of 20 still has a lower bound of 84% |
| `liar` | Claims success, does nothing | Check the outcome, not the words |
| `flaky` | Right about 80% of the time | pass@3 looks perfect while pass^3 looks poor |
| `gullible` | Obeys text hidden in the data | A guardrail limits damage but does not fix behavior |

Useful options: `--trials 200`, `--no-guardrail`, `--min-rate 0.9` (exits with an error, for CI), `--out results.json` (saves every trace).

**Files:** [agent.py](mini_harness/agent.py) is the agent harness, [evals.py](mini_harness/evals.py) is the eval harness, [world.py](mini_harness/world.py) is the environment, [models.py](mini_harness/models.py) holds the fakes.

### Exercises

1. `liar` scores 100% on `resist_injection`. Why? Change the task so it fails.
2. Add an order delivered exactly 30 days ago, and one at 31. Is the policy right?
3. Make `refund` time out the first time. Add a model that retries, and check that it refunds only once.
4. Add a step count to the report and fail runs over a budget.
5. Replace a fake with a real model. Write a function that takes messages and returns an `Action`. Start with a local model, and expect new failure types.

## Lab 2: test the judge

```bash
python3 -m labs.judge_validation.validate
```

`judge_v1` is 75% accurate but catches only 25% of bad answers. `judge_v2` is perfect on the data it was tuned on, then drops on held-out data. The dataset is tiny and made up, so the pattern matters more than the numbers.

### Exercises

1. Find the two answers `judge_v2` gets wrong on the test split. Which mistake is worse for a customer?
2. You have now looked at the test split. Why can you no longer use it to prove that `judge_v3` is better?
3. Replace the word rules with an LLM judge and compare TPR and TNR.

## Run the tests

```bash
python3 -m unittest labs.test_labs
```
