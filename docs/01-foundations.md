# 1. Foundations

[Home](../README.md) · Previous: [The role](00-the-role.md) · Next: [Agent harness](02-agent-harness.md)

Learn enough to test these systems well. You do not need to train models or study advanced math first.

## 1.1 Python and engineering basics

**Learn:** functions, classes, type hints, JSON, HTTP calls, virtual environments, `pytest`, basic async, Git, Docker, and one CI system.

**Why:** most eval tooling is Python first. TypeScript is a useful second language, especially with Playwright and promptfoo.

**You are ready when** you can write a script that sends 50 inputs to an API, retries on failure, and saves results as JSON.

**Learn it free:** [Official Python tutorial](https://docs.python.org/3/tutorial/) · [pytest docs](https://docs.pytest.org/en/stable/getting-started.html) · [Docker get started](https://docs.docker.com/get-started/)

## 1.2 How LLMs behave

| Concept | Why a tester cares |
|---|---|
| **Tokens** | They drive cost, latency and limits. Odd splits can explain odd spelling or counting errors. |
| **Context window** | Too much text can push out or bury what matters. Test long inputs. |
| **Sampling and temperature** | Output varies between runs. Even temperature 0 does not guarantee identical output. |
| **Training cutoff** | The model may not know recent facts unless you supply them. |
| **Hallucination** | Fluent, confident and wrong. Tone tells you nothing about truth. |
| **Reasoning models** | They spend extra tokens before answering, so measure latency and cost as well as quality. |

**Learn it free:** [3Blue1Brown on neural networks and LLMs](https://www.3blue1brown.com/topics/neural-networks) · [Hugging Face LLM course](https://huggingface.co/learn/llm-course) · [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) · [mlabonne's LLM course](https://github.com/mlabonne/llm-course) for depth

## 1.3 Prompting

**Learn:** clear instructions, examples, output formats, system versus user messages, splitting work into steps.

**Tester's view:** a prompt is code. Version it, review it, and run evals when it changes.

**Learn it free:** [Anthropic's interactive prompt tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial) · [Prompt Engineering Guide](https://www.promptingguide.ai/) · [OpenAI Cookbook](https://github.com/openai/openai-cookbook)

## 1.4 Structured output and tool calling

Models can return JSON that matches a schema, and can ask your code to run a function. This is the bridge from chatbot to agent.

**Test:** valid schema, missing fields, wrong types, right tool, right arguments, and what happens when the tool errors or times out. Valid JSON can still hold a wrong answer, so check the values too.

## 1.5 Context engineering

Prompting asks "how do I word this?" Context engineering asks "what should the model see right now?" That covers instructions, history, retrieved documents, tool results and memory.

**Test:** missing context, stale context, conflicting sources, and important facts buried in the middle of long input.

**Read:** [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

## 1.6 RAG (retrieval-augmented generation)

```mermaid
flowchart LR
  D[Documents] --> C[Split into chunks] --> E[Embed and index]
  Q[Question] --> R[Retrieve chunks]
  E --> R --> G[Model writes answer] --> A[Answer with sources]
```

Each arrow is a place to test. The most common mistake is testing only the final answer, which cannot tell you whether search or writing failed. See [Section 5](05-testing-ai-systems.md#51-rag).

**Learn it free:** [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) · [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)

## 1.7 Practice without paying

[Ollama](https://github.com/ollama/ollama) runs open models on your own machine. Small local models make more mistakes, which is useful when you are learning to find failures.

## 1.8 Exercise

Ask a model the same question 20 times. Save every answer. Write one pass/fail rule, grade all 20 by hand, and report the rate. You have just run your first eval.
