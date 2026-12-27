# 11. 12-week plan

[Home](../README.md) · Previous: [Projects and career](10-projects-and-career.md) · Next: [Tools](12-tools.md)

This assumes 6 to 8 hours a week alongside a job. It is a suggestion. Slow down, or skip what you know. **If a week is short, do the output and skip the reading.**

| Week | Focus | Output |
|---|---|---|
| 1 | [Foundations 1.1 to 1.3](01-foundations.md). Set up Python and a local or hosted model | Script that asks 20 times and saves the answers |
| 2 | [Foundations 1.4 to 1.6](01-foundations.md). Tool calling and RAG | Tiny RAG app over your own notes |
| 3 | [Evals 3.1 to 3.3](03-evals.md). Error analysis | **Project 1:** ranked failure table |
| 4 | [Evals 3.4 to 3.7](03-evals.md). Graders and judges | **Project 4:** judge with TPR and TNR |
| 5 | [Agent harness](02-agent-harness.md). Read and change the lab | Your own agent loop with two tools |
| 6 | [Eval harness](04-eval-harness.md). Trials, isolation, statistics | Your agent evaluated with 10 tasks |
| 7 | [Testing AI systems](05-testing-ai-systems.md). RAG and agents | Retrieval and answer scores, separately |
| 8 | [MCP and skills](05-testing-ai-systems.md#54-mcp-servers) | **Project 5:** MCP tests in CI |
| 9 | [AI in your current role](06-ai-in-your-current-role.md) | **Project 2:** mutation test audit |
| 10 | [Security](07-security-and-safety.md) | Injection tests against your own agent |
| 11 | [Production](08-production.md) and [Governance](09-governance.md) | Tracing on, release checklist filled in |
| 12 | [Projects and career](10-projects-and-career.md) | **Project 6** published, with write-up |

## 11.1 Only have one weekend?

1. Read [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents).
2. Run the [labs](../labs/README.md) and do two exercises.
3. Do error analysis on 30 outputs from an AI tool you use.

## 11.2 Check yourself at the end

You are ready to apply when you can do these without notes:

- [ ] Explain both kinds of harness with a diagram
- [ ] Show failure types you found yourself
- [ ] Show a judge you validated, and where it is still wrong
- [ ] Explain a result with its uncertainty
- [ ] Show a CI gate that stopped a bad change
- [ ] Demonstrate an attack on your own agent, and the fix
