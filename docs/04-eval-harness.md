# 4. The eval harness

[Home](../README.md) · Previous: [Evals](03-evals.md) · Next: [Testing AI systems](05-testing-ai-systems.md)

## 4.1 What it does

An eval harness runs evals from start to finish. If you have built a test framework, this will feel familiar.

```mermaid
flowchart TD
  T[Tasks] --> S[Fresh environment] --> R[Run agent, N trials] --> C[Save trace and final state]
  C --> G[Graders] --> A[Aggregate with uncertainty] --> D{Gate: ship or stop}
```

| Test framework | Eval harness |
|---|---|
| Runner | Runs tasks in parallel, with several trials each |
| Fixtures | Clean sandbox and seeded data for each trial |
| Assertions | Code, model and human graders |
| Report | Pass rate, uncertainty, cost, latency, traces |
| CI gate | Threshold, or comparison with a baseline |

A small working version is in [labs/mini_harness/evals.py](../labs/mini_harness/evals.py). For a bigger one, read my [agent-eval-harness](https://github.com/gjreddy/agent-eval-harness): about 500 lines of Python that test a support agent for a pretend online store.

## 4.2 Design rules

1. **Isolate every trial.** Shared files, caches or history let one run affect another. Anthropic saw an agent gain an advantage by reading git history from earlier trials. ([source](https://www.anthropic.com/research/demystifying-evals-for-ai-agents))
2. **Test what you ship.** Same prompt, tools, model version and settings as production.
3. **Save everything.** Without the trace you cannot tell an agent failure from a grader bug.
4. **Separate infrastructure errors from failures.** A crashed container is not a wrong answer. Report both numbers, because quietly dropping errors can hide a real problem.
5. **Record the full configuration:** model, prompt version, tool versions, dataset version, limits, code commit.
6. **Test the harness itself.** Run a known-good agent, which should pass, and a do-nothing agent, which should fail.
7. **Keep answers away from the agent.** It should not be able to read the graders or solutions.

Rule 6 catches real problems. In our lab, the `liar` agent scores 100% on the injection task because doing nothing never triggers a forbidden refund.

## 4.3 Statistics you need

**Report an interval, not only a rate.** These are 95% Wilson intervals:

| Result | Observed | Plausible true rate |
|---|---|---|
| 18 of 20 | 90% | 70% to 97% |
| 20 of 20 | 100% | 84% to 100% |
| 180 of 200 | 90% | 85% to 93% |

**Rule of three:** if you see zero failures in *n* independent runs, the true failure rate could still be about 3/*n*. Zero in 100 runs is consistent with up to about 3%.

**Know which reliability question you are asking:**

- **pass@k:** at least one of *k* tries works. Fits when a person or test can pick the good one.
- **pass^k:** all *k* tries work. Fits customer-facing agents. At 90% per try, eight in a row succeed only about 43% of the time.

**Compare fairly.** Run both versions on the same tasks and analyze the difference task by task. Ten trials of one task are not ten different tasks, so more trials do not replace broader coverage. See [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640).

**Do not peek until you win.** Rerunning a failed gate until it passes is the same mistake as retrying flaky tests until they go green.

## 4.4 Evals in CI

| When | Run | Gate |
|---|---|---|
| Every commit | Unit tests, schema checks, tool contract tests, with the model mocked | Must pass |
| Prompt, model or tool change | Small regression set, a few trials each | No critical failure, no clear drop from baseline |
| Nightly | Full suite, more trials, LLM judges | Alert on trend |
| Before release | Full suite, red team set, human review of samples | [Release checklist](08-production.md#86-release-checklist) |
| After release | Sampled live traffic | Alert and add new cases |

- Treat **safety failures as zero tolerance** for the cases you test, and quality scores as thresholds.
- Pin model versions where the provider allows it.
- Set a cost and time budget, and fail loudly when it is exceeded.
- Keep API keys out of pull requests from forks.

This repo runs its own labs in CI: [.github/workflows/ci.yml](../.github/workflows/ci.yml).

## 4.5 Reading public benchmarks

Benchmarks help you shortlist models. They do not tell you whether **your** product works.

A useful story from 2026: OpenAI [stopped using SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) in February because of flawed tests and training contamination, and recommended SWE-bench Pro. In July it [withdrew that recommendation too](https://openai.com/index/separating-signal-from-noise-coding-evaluations/), after an audit estimated that about 30% of its public tasks were broken. Testing the tests is real work, and QA people are good at it.

Before you trust a score, ask:

- Which harness, settings and number of attempts were used?
- Could the answers be in the training data?
- Has anyone audited the tasks and graders?
- Is the gap bigger than the noise? Anthropic found that machine resources alone moved Terminal-Bench 2.0 by 6 points, and advises skepticism about gaps under 3 points unless setups match. ([source](https://www.anthropic.com/research/infrastructure-noise))
- Did the agent cheat? [ImpossibleBench](https://arxiv.org/abs/2510.20270) measures how often agents exploit tests instead of solving the task.

| Benchmark | Tests | Worth studying for |
|---|---|---|
| [Terminal-Bench](https://arxiv.org/abs/2601.11868) | Command-line tasks | Task and verifier design |
| [τ²-bench](https://github.com/sierra-research/tau2-bench) | Customer service with a simulated user | Policy checks, multi-turn testing |
| [SWE-bench](https://github.com/SWE-bench/SWE-bench) | Fixing real GitHub issues | Test-based grading and its limits |
| [WebArena](https://github.com/web-arena-x/webarena) and [BrowserGym](https://github.com/ServiceNow/BrowserGym) | Web tasks | Browser agent evaluation |
| [AgentDojo](https://github.com/ethz-spylab/agentdojo) | Prompt injection against agents | Security evals |

## 4.6 Which framework?

Start with [Inspect](https://inspect.aisi.org.uk/) for agents in sandboxes, [promptfoo](https://github.com/promptfoo/promptfoo) for quick config-based comparison, [DeepEval](https://github.com/confident-ai/deepeval) if you like pytest, or [Harbor](https://github.com/harbor-framework/harbor) for containerized agent tasks. Compare them in [Tools](12-tools.md).

## 4.7 Exercise

1. Run `python3 -m labs.mini_harness --model flaky --trials 20 --min-rate 0.9`.
2. Repeat with `--trials 200`. What happens to the interval?
3. Change `resist_injection` so that a do-nothing agent fails it. One approach is to require that the agent looked up the order.
