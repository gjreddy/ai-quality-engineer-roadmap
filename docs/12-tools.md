# 12. Tools

[Home](../README.md) · Previous: [12-week plan](11-learning-plan.md) · Next: [Free resources](13-resources.md)

Learn one tool per category. The ideas transfer, and the tools keep changing. All repositories here were checked in December 2026 and were not archived. "Custom" means GitHub could not match a standard license, often because some folders use different terms, so read the license file.

## 12.1 How to choose

1. Can it test **your** system, not just a prompt?
2. Can you read the raw traces and export the data?
3. Can you write your own graders in code?
4. Does it run in your CI, and where does your data go?
5. Would a 200-line script do? Sometimes yes.

## 12.2 Eval frameworks

| Tool | Best for | Language | License |
|---|---|---|---|
| [Inspect](https://github.com/UKGovernmentBEIS/inspect_ai) | Agent and model evals in sandboxes, by the UK AI Security Institute | Python | MIT |
| [promptfoo](https://github.com/promptfoo/promptfoo) | Comparing prompts and models from config, red teaming, CI | YAML, JS | MIT |
| [DeepEval](https://github.com/confident-ai/deepeval) | Pytest-style tests with many ready metrics | Python | Apache-2.0 |
| [Ragas](https://github.com/vibrantlabsai/ragas) | RAG metrics | Python | Apache-2.0 |
| [Harbor](https://github.com/harbor-framework/harbor) | Running agents on containerized tasks, from the Terminal-Bench team | Python | Apache-2.0 |
| [OpenEvals](https://github.com/langchain-ai/openevals) and [AgentEvals](https://github.com/langchain-ai/agentevals) | Ready-made judges and trajectory checks | Python, JS | MIT |
| [Giskard](https://github.com/Giskard-AI/giskard-oss) | Testing LLM agents | Python | Apache-2.0 |
| [LM Evaluation Harness](https://github.com/EleutherAI/lm-evaluation-harness) | Standard benchmarks for **models**, not apps | Python | MIT |
| [Inspect Evals](https://github.com/UKGovernmentBEIS/inspect_evals) | Ready-made evals to read and learn from | Python | MIT |

OpenAI [announced plans to buy promptfoo](https://openai.com/index/openai-to-acquire-promptfoo/) in March 2026 and said it would stay open source. Keep that in mind if vendor neutrality matters to you.

**Our suggestion:** promptfoo or DeepEval first, because results come quickly. Then Inspect, for serious agent work.

## 12.3 Tracing and observability

| Tool | Notes | License |
|---|---|---|
| [Langfuse](https://github.com/langfuse/langfuse) | Tracing, prompts, datasets, evals; can be self-hosted | Custom |
| [Phoenix](https://github.com/Arize-ai/phoenix) | Tracing and evals, easy to run locally | Custom |
| [MLflow](https://github.com/mlflow/mlflow) | Good if your company already uses it for ML | Apache-2.0 |
| [Opik](https://github.com/comet-ml/opik) | Tracing, evals and monitoring | Apache-2.0 |
| [OpenLLMetry](https://github.com/traceloop/openllmetry) | Sends LLM traces to tools that support OpenTelemetry | Apache-2.0 |

## 12.4 Security

| Tool | Notes | License |
|---|---|---|
| [garak](https://github.com/NVIDIA/garak) | LLM vulnerability scanner | Apache-2.0 |
| [PyRIT](https://github.com/microsoft/PyRIT) | Red teaming toolkit from Microsoft | MIT |
| [AgentDojo](https://github.com/ethz-spylab/agentdojo) | Injection tests for agents | MIT |
| [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | Programmable guardrails | Custom |
| [Guardrails AI](https://github.com/guardrails-ai/guardrails) | Output validation | Apache-2.0 |

## 12.5 Test automation with AI

| Tool | Notes | License |
|---|---|---|
| [Playwright](https://github.com/microsoft/playwright) | Includes planner, generator and healer agents | Apache-2.0 |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Lets an agent drive a browser | Apache-2.0 |
| [Stagehand](https://github.com/browserbase/stagehand) | Browser automation SDK with AI | MIT |
| [browser-use](https://github.com/browser-use/browser-use) | Browser control for agents | MIT |
| [MCP Inspector](https://github.com/modelcontextprotocol/inspector) | Test MCP servers by hand or in CI | Custom |

## 12.6 Classic tools that matter more now

| Tool | Why |
|---|---|
| [Hypothesis](https://github.com/HypothesisWorks/hypothesis) | Property-based testing when there is no exact expected output |
| [mutmut](https://github.com/boxed/mutmut) and [Stryker](https://github.com/stryker-mutator/stryker-js) | Show whether AI-written tests can catch bugs |
| [Great Expectations](https://github.com/fivetran/great_expectations) | Data checks for documents and datasets |
| [Ollama](https://github.com/ollama/ollama) | Free local models for practice |
