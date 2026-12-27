# 2. The agent harness

[Home](../README.md) · Previous: [Foundations](01-foundations.md) · Next: [Evals](03-evals.md)

## 2.1 What it is

**Agent = model + harness.** The model decides. The harness does everything else: runs the loop, calls tools, manages context, enforces limits and records what happened. ([LangChain's explanation](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness/))

```mermaid
flowchart TD
  U[User request] --> X[Build context]
  X --> M{Model decides}
  M -->|tool call| P[Permission check]
  P -->|allowed| T[Run tool in sandbox]
  P -->|blocked| X
  T --> O[Record result in trace] --> X
  M -->|finished| V[Verify] --> F[Final answer]
```

You can read a working version in about 60 lines: [labs/mini_harness/agent.py](../labs/mini_harness/agent.py).

## 2.2 Parts, failures and tests

This table is the heart of the section. Use it as a test design checklist.

| Part | What it does | How it fails | What to test |
|---|---|---|---|
| **Loop** | Repeats think, act, observe | Never stops, stops early, repeats itself | Step, time and cost limits; behavior at the limit |
| **Tools** | Lets the model act | Wrong tool, bad arguments, vague errors | Selection, arguments, timeouts, retries, duplicate calls |
| **Context** | Chooses what the model sees | Key fact dropped or buried, stale data | Long sessions, conflicting data, large tool results |
| **Compaction** | Shortens long history | Forgets a constraint | Set a rule early, check it still holds after compaction |
| **Memory** | Keeps facts between sessions | Wrong, outdated or another user's data | Update, delete, expiry, isolation between users |
| **Permissions** | Decides what is allowed | Too broad, or enforced only by prompt | Forbidden actions are blocked in code |
| **Sandbox** | Limits the damage | Escapes, leaks, leftover state | File and network limits, cleanup |
| **Human approval** | Stops risky actions | Skipped, or approved without reading | Trigger rules, clear wording, denial path |
| **Subagents** | Splits up work | Lost context, conflicting changes | Handoffs, partial failure, merged result |
| **Verification** | Checks the work | Agent approves its own bad work | Independent checks, false "done" claims |
| **Recovery** | Resumes after failure | Repeats a payment or email | Kill it midway, resume, check for duplicates |
| **Tracing** | Records each step | Missing steps, leaked secrets | Every call logged, sensitive data removed |

## 2.3 Why the harness deserves its own tests

- **It moves scores a lot.** LangChain reported going from 52.8 to 66.5 on Terminal-Bench 2.0 by changing only the harness, with the model fixed. ([source](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering/))
- **Agents are generous graders of their own work.** Anthropic found that separating the agent that builds from the agent that judges helps, though the judge still needs tuning. ([source](https://www.anthropic.com/research/harness-design-long-running-apps))
- **Agents declare victory early.** In long tasks they may mark features done without testing end to end. A written feature list and browser checks helped. ([source](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents))

## 2.4 Harness engineering for coding agents

If your team uses coding agents, you can shape the setup around them. This is a natural job for QA. Birgitta Böckeler's [article on martinfowler.com](https://martinfowler.com/articles/harness-engineering.html) gives a clear model:

| | Fast and deterministic | Judgment-based |
|---|---|---|
| **Guides** (before the agent acts) | Project templates, code generators | `AGENTS.md`, skills, written conventions |
| **Sensors** (after the agent acts) | Tests, linters, type checks, mutation tests | AI code review, LLM judges |

Practical steps:

1. **Make failures readable.** Write error messages that say what to fix.
2. **Keep instructions short.** OpenAI's team found one huge `AGENTS.md` failed, and used a short one that points to detailed docs. ([source](https://openai.com/index/harness-engineering/))
3. **Give agents eyes.** Let them open the app, read logs and see screenshots.
4. **Run cheap checks often** and expensive checks later in the pipeline.
5. **When a mistake repeats, fix the harness.** Add a check or a rule instead of correcting it by hand again.
6. **Protect the tests.** An agent told to make tests pass may edit them. Review test changes separately.

## 2.5 Study and build

- [Building effective agents](https://www.anthropic.com/research/building-effective-agents): simple patterns, and when not to use an agent
- [Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents)
- [12-Factor Agents](https://github.com/humanlayer/12-factor-agents): design principles
- [learn-claude-code](https://github.com/shareAI-lab/learn-claude-code): build a small coding harness step by step
- [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent): a very small agent worth reading in full
- [Hugging Face Agents Course](https://huggingface.co/learn/agents-course) and [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners)
- Frameworks to try: [LangGraph](https://github.com/langchain-ai/langgraph), [OpenAI Agents SDK](https://github.com/openai/openai-agents-python), [smolagents](https://github.com/huggingface/smolagents), [Pydantic AI](https://github.com/pydantic/pydantic-ai), [Google ADK](https://github.com/google/adk-python)

Build one loop by hand before you use a framework. You will debug frameworks much faster afterward.

## 2.6 Exercise

Run `python3 -m labs.mini_harness --model gullible`, then add `--no-guardrail`. Compare the two failures. What did the permission check prevent, and what did it not fix?
