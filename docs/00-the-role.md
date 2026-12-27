# 0. The role

[Home](../README.md) · Next: [Foundations](01-foundations.md)

## 0.1 Two different jobs

People use "AI testing" for two things. Know which one you are aiming for.

| | Testing **with** AI | Testing **of** AI |
|---|---|---|
| What you do | Use AI to plan, write, run and maintain tests | Measure whether an AI product is good, safe and reliable |
| Product under test | Any software | Chatbots, copilots, RAG, agents |
| Core skill | Reviewing AI output critically | Designing evals |
| Asked for in 103 QE job posts ([see 0.3](#03-what-employers-ask-for)) | 50 of them | 10 of them |
| Start with | [Section 6](06-ai-in-your-current-role.md) | [Section 3](03-evals.md) |

The first is the easiest place to begin, because you can practice at work this week. The second is what most "AI quality engineer" job posts describe.

## 0.2 Titles to search for

The title is not settled. Search for: AI Quality Engineer, AI SDET, AI Evals Engineer, Evaluation Engineer, AI Test and Evaluation Engineer, QA Engineer (AI Systems), and Applied AI Engineer with an evals focus.

## 0.3 What employers ask for

On December 27, 2026, I had AI go through 103 open QE job posts from the career pages of 57 companies and count what they ask for. It is a small sample and it leans toward tech.

| They ask for | Posts, out of 103 |
|---|---|
| Test automation | 97 |
| Test plans or test cases | 89 |
| Coding (57 name Python) | 82 |
| Debugging | 71 |
| CI/CD | 67 |
| API testing | 58 |
| **Using AI** in your own testing | 50 |
| SQL or data checks | 34 |
| **Testing the AI** itself | 10 |

The skills at the top are the ones you already have. About half of the posts also expect you to use AI at work. Only about one in ten wants somebody to test the AI itself, and that is the job most of this guide prepares you for.

Posts for that job ask for more. This list comes from reading three of them in December 2026 ([Lucidity](https://freehire.me/jobs/sdet-ai-evaluation-lucidity-fhfuxbb6), [Spore N Sprouts](https://freehire.me/jobs/ai-evals-engineer-sdet-spore-n-sprouts-g4uz3r7t), [Jobgether](https://freehire.me/jobs/ai-software-development-engineer-in-test-ai-sdet-jobgether-rwwqamm2)). Three posts are not a survey, and posts expire.

- Strong coding, usually Python
- Building eval datasets, checks and pipelines, **not just using a chatbot**
- RAG and agent testing, including tool calls
- Quality gates in CI/CD
- Handling non-deterministic output, hallucination and regressions
- LLM-as-a-judge, and prompt injection testing
- Tools such as DeepEval, Ragas, promptfoo, LangSmith or Langfuse
- Classic automation such as Playwright and pytest, plus Docker and a cloud

Your existing automation skills are on that list. You are adding to them, not starting over.

## 0.4 What carries over

| You already know | In AI quality it becomes |
|---|---|
| Test case | Task with success criteria |
| Assertion | Grader (code, model or human) |
| Expected result | Rubric, reference answer or required end state |
| Flaky test triage | Separating model variance from harness bugs |
| Regression suite | Regression evals that should stay near 100% |
| Exploratory testing | Error analysis and red teaming |
| Test data management | Golden, adversarial and production-derived datasets |
| Test environment | Isolated sandbox per trial |
| Logs | Traces of every step and tool call |
| Severity and risk | Which failure modes to measure first |

## 0.5 What is new

- **Results are rates.** "Passed" becomes "passed 17 of 20 runs".
- **The oracle is hard.** Many outputs have several right answers.
- **Your checker can be wrong.** An LLM judge has its own error rate.
- **Behavior can change without a code change**, for example when a provider updates a model.
- **The input is an attack surface.** Any text the model reads may contain instructions.

## 0.6 Self-assessment

Score each from 0 (never heard of it) to 3 (could teach it). Start with your lowest scores.

| Skill | Section |
|---|---|
| Write and debug a Python script that calls an API | [1](01-foundations.md) |
| Explain tokens, context window and temperature | [1](01-foundations.md) |
| Draw an agent loop and name what can fail at each step | [2](02-agent-harness.md) |
| Turn 50 transcripts into a ranked list of failure types | [3](03-evals.md) |
| Validate an LLM judge against human labels | [3](03-evals.md) |
| Explain why 18/20 is not "90% reliable" | [4](04-eval-harness.md) |
| Test retrieval separately from generation | [5](05-testing-ai-systems.md) |
| Spot an AI-written test that asserts nothing useful | [6](06-ai-in-your-current-role.md) |
| Design an indirect prompt injection test | [7](07-security-and-safety.md) |
| Turn a production failure into a regression eval | [8](08-production.md) |
