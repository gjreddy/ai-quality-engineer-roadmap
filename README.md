# AI Quality Engineer Roadmap

A free, open guide for SDETs, QEs and QA engineers who want to **move into AI quality engineering**, or **use AI well in the job they already have**.

It covers what to learn, in what order, where to learn it for free, and how to prove you can do it. It includes small labs that run on your laptop with no API key.

Made by [Jyotheeswara Reddy Gottam](https://www.linkedin.com/in/gjreddy/). [Why and how](#who-made-this).

*Last reviewed: December 2026. This field moves fast, so check dates on anything you rely on.*

## The idea in one minute

Your testing instincts still apply. What changes is the thing under test: the same input can give different outputs, "correct" is often a judgment, and the system can take actions on its own.

Two words cause most of the confusion:

| | Agent harness | Eval harness |
|---|---|---|
| **What it is** | Everything around the model that lets it act: loop, tools, context, permissions, memory | Everything that measures the agent: tasks, repeated trials, graders, reports |
| **QA comparison** | The application under test | The test framework and its runner |
| **Main question** | Can it do the job safely? | How do we know, and how sure are we? |
| **Learn it in** | [Section 2](docs/02-agent-harness.md) | [Section 4](docs/04-eval-harness.md) |

When you evaluate an agent, you are testing the model **and** its harness together. A change to either one can break it.

## Pick your path

| Your goal | Read | Then do |
|---|---|---|
| **Use AI in my current QA role** | [1](docs/01-foundations.md), [6](docs/06-ai-in-your-current-role.md), then [3](docs/03-evals.md) | Projects 1 and 2 |
| **Become an AI quality engineer** | All sections in order | [12-week plan](docs/11-learning-plan.md) |
| **Test an AI feature that ships soon** | [3](docs/03-evals.md), [5](docs/05-testing-ai-systems.md), [7](docs/07-security-and-safety.md) | [Release checklist](docs/08-production.md#86-release-checklist) |
| **Just show me something working** | [Labs](labs/README.md) | About 15 minutes |

## Contents

| # | Section | What is inside |
|---|---|---|
| 0 | [The role](docs/00-the-role.md) | What the job is, what carries over from QA, self-assessment |
| 1 | [Foundations](docs/01-foundations.md) | Python, LLM basics, prompting, context, RAG, tool calling |
| 2 | [Agent harness](docs/02-agent-harness.md) | Parts of an agent, how each part fails, harness engineering |
| 3 | [Evals](docs/03-evals.md) | Error analysis, datasets, graders, LLM judges |
| 4 | [Eval harness](docs/04-eval-harness.md) | Trials, isolation, statistics, CI gates, benchmarks |
| 5 | [Testing AI systems](docs/05-testing-ai-systems.md) | RAG, agents, multi-turn, MCP, skills, browser agents |
| 6 | [AI in your current role](docs/06-ai-in-your-current-role.md) | Test design, Playwright agents, reviewing AI-written tests |
| 7 | [Security and safety](docs/07-security-and-safety.md) | Prompt injection, OWASP lists, red teaming, guardrails |
| 8 | [Production](docs/08-production.md) | Tracing, online evals, drift, cost, release checklist |
| 9 | [Governance](docs/09-governance.md) | EU AI Act, NIST, evidence, certifications |
| 10 | [Projects and career](docs/10-projects-and-career.md) | Portfolio projects, interview questions, resume wording |
| 11 | [12-week plan](docs/11-learning-plan.md) | Week-by-week schedule |
| 12 | [Tools](docs/12-tools.md) | Open-source tools, and how to choose |
| 13 | [Free resources](docs/13-resources.md) | Courses, articles and papers |
| 14 | [Glossary](docs/14-glossary.md) | Plain-language definitions |

## Try it now

You need Python 3.9 or newer. There is nothing to install.

```bash
git clone https://github.com/gjreddy/ai-quality-engineer-roadmap.git
cd ai-quality-engineer-roadmap
python3 -m labs.mini_harness --model liar
```

This runs an agent that says "Your refund is complete" without refunding anything. A check on its words passes it. A check on the database catches it. That gap is a large part of this job.

## If you only remember five things

1. **Read real outputs first.** Look at transcripts before you choose metrics or tools.
2. **Check what happened, not what the agent said.**
3. **One pass proves little.** Run repeated trials and report the uncertainty.
4. **Test your judge** against human labels before you trust its scores.
5. **Put hard limits in code.** A prompt is a request, not a control.

## Who made this

I'm [Jyotheeswara Reddy Gottam](https://www.linkedin.com/in/gjreddy/), and I've been testing online stores since 2012.

I kept hearing the word "evals" and wanted to understand it properly, so I built a [tiny eval harness](https://github.com/gjreddy/agent-eval-harness) from scratch. You can read it in one sitting. This roadmap is for anybody making the same move, from SDET, QE or QA into AI quality, or bringing AI into the job they already have.

I used AI to help with the research, the writing and the code. Every link was tested, and the numbers were checked at their sources, in December 2026. If something is wrong or out of date, please [tell me](CONTRIBUTING.md).

## Contributing

Corrections and better free resources are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE). Linked resources belong to their authors and have their own terms.
