# 13. Free resources

[Home](../README.md) · Previous: [Tools](12-tools.md) · Next: [Glossary](14-glossary.md)

Everything here was free to read or start when reviewed in December 2026. Certificates, exams and API usage may cost money. ⭐ marks where to begin.

## 13.1 Courses

| Course | Covers |
|---|---|
| ⭐ [Hugging Face Agents Course](https://huggingface.co/learn/agents-course) | Agents from the basics, with several frameworks |
| ⭐ [Evaluating AI Agents, DeepLearning.AI](https://www.deeplearning.ai/courses/evaluating-ai-agents) | Tracing and evaluating agents, in under three hours |
| [Google and Kaggle 5-Day AI Evaluation Intensive](https://blog.google/innovation-and-ai/technology/developers-tools/kaggle-ai-evaluation-intensive-course-january-2027/) | Agent evaluation, live January 25 to 29, 2027 |
| [AI Agents for Beginners, Microsoft](https://github.com/microsoft/ai-agents-for-beginners) | Agent design, with code |
| [Generative AI for Beginners, Microsoft](https://github.com/microsoft/generative-ai-for-beginners) | Broad introduction |
| [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) | Practical RAG, evaluation and monitoring |
| [Agent Evals: Zero to Expert](https://mahesh0431.github.io/agent-evals-zero-to-expert/) | Visual, self-paced introduction to agent evals |
| [Hugging Face LLM Course](https://huggingface.co/learn/llm-course) | How language models work |
| [LangChain Academy](https://academy.langchain.com/) | LangGraph, and testing agents |
| [Anthropic Academy](https://anthropic.skilljar.com/) | Claude API, MCP and agent courses |

## 13.2 Articles

**Evals**
- ⭐ [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), Anthropic
- ⭐ [LLM evals FAQ](https://hamel.dev/blog/posts/evals-faq/), Hamel Husain and Shreya Shankar
- [Your AI product needs evals](https://hamel.dev/blog/posts/evals/), Hamel Husain
- [Evaluating LLM evaluators](https://eugeneyan.com/writing/llm-evaluators/), Eugene Yan
- [Infrastructure noise in agentic coding evals](https://www.anthropic.com/research/infrastructure-noise), Anthropic
- [Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/), OpenAI

**Agent harnesses**
- ⭐ [Building effective agents](https://www.anthropic.com/research/building-effective-agents), Anthropic
- ⭐ [Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html), Birgitta Böckeler
- [The anatomy of an agent harness](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness/), LangChain
- [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents), Anthropic
- [Harness design for long-running apps](https://www.anthropic.com/research/harness-design-long-running-apps), Anthropic
- [Harness engineering](https://openai.com/index/harness-engineering/), OpenAI
- [Context engineering for agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents), Anthropic

Several of these come from companies that sell AI products. The methods are useful, but treat product claims with normal care.

## 13.3 Code to read

- [agent-eval-harness](https://github.com/gjreddy/agent-eval-harness): my own small eval harness, with pretend agents that fail in known ways
- [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) and [learn-claude-code](https://github.com/shareAI-lab/learn-claude-code): small agent harnesses
- [Inspect Evals](https://github.com/UKGovernmentBEIS/inspect_evals): how others write evals
- [Claude Cookbooks](https://github.com/anthropics/claude-cookbooks) and [OpenAI Cookbook](https://github.com/openai/openai-cookbook): worked examples

## 13.4 Papers

You do not need to read papers to do this job. These are the ones most worth your time.

| Paper | Why |
|---|---|
| [Judging LLM-as-a-Judge](https://arxiv.org/abs/2306.05685) | Where judges work, and their biases |
| [Who Validates the Validators?](https://arxiv.org/abs/2404.12272) | Criteria change as you grade |
| [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640) | Statistics for evals |
| [τ-bench](https://arxiv.org/abs/2406.12045) | Introduces pass^k and state-based grading |
| [AgentDojo](https://arxiv.org/abs/2406.13352) | Testing agents under injection |
| [ImpossibleBench](https://arxiv.org/abs/2510.20270) | How agents cheat on tests |
| [Mutation-guided test generation at Meta](https://arxiv.org/abs/2501.12862) | AI-written tests with quality checks |
| [All Smoke, No Alarm](https://arxiv.org/abs/2606.18168) | Weak checks in agent-written tests |

## 13.5 Security

- ⭐ [OWASP GenAI Security Project](https://genai.owasp.org/)
- [PortSwigger Web LLM attacks](https://portswigger.net/web-security/llm-attacks), with labs
- [MITRE ATLAS](https://atlas.mitre.org/)
- [Lakera's prompt injection game](https://play.lakera.ai/agent-breaker)

## 13.6 Practice targets

Use your own app where you can. For classic automation practice, these are built for testing: [The Internet](https://the-internet.herokuapp.com/), [TodoMVC](https://demo.playwright.dev/todomvc/), [Restful Booker](https://restful-booker.herokuapp.com/).
