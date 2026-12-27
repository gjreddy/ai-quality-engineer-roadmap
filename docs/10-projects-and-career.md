# 10. Projects and career

[Home](../README.md) · Previous: [Governance](09-governance.md) · Next: [12-week plan](11-learning-plan.md)

## 10.1 Portfolio projects

Two finished projects with honest write-ups beat ten tutorials. Each one below produces something you can show.

| # | Project | Show | Level |
|---|---|---|---|
| 1 | **Error analysis** of a public AI assistant | Ranked failure table from 50+ outputs | Beginner |
| 2 | **AI-written test audit:** generate tests for a small app, then run mutation testing | How many bugs the tests missed, and why | Beginner |
| 3 | **RAG evaluation** with separate retrieval and answer scores | A case where retrieval was at fault, and the fix | Intermediate |
| 4 | **Judge validation** against 100+ human labels | TPR, TNR, and what you learned from disagreements | Intermediate |
| 5 | **MCP server test suite** in CI | Schema, error, permission and tool-choice tests | Intermediate |
| 6 | **Agent harness plus eval harness** with sandbox, repeated trials and a CI gate | A regression your gate caught | Advanced |
| 7 | **Agent red team** of your own demo app | Attack success before and after fixes, plus normal task success | Advanced |

**Recommended set:** project 1, then 4, then 6.

### What to put in each write-up

1. The decision this work supports
2. How the system works, in one diagram
3. Failure types, with real examples
4. Method: tasks, trials, graders
5. Results with intervals and cost
6. What the eval **does not** cover
7. What you would do next

Point 6 is what separates strong candidates. Never use employer data or confidential prompts.

## 10.2 Interview practice

**Concepts**

<details><summary>What is the difference between an agent harness and an eval harness?</summary>

The agent harness lets the model act: loop, tools, context, permissions. The eval harness measures it: tasks, isolated trials, graders, reports. An agent score reflects the model and its harness together.
</details>

<details><summary>How do you test something with no single right answer?</summary>

Check end state where one exists. Use properties that must always hold, metamorphic relations, and narrow pass/fail rubrics. Use a validated judge for the rest, and people for calibration.
</details>

<details><summary>The agent passed 20 of 20. Can we ship?</summary>

Not on that alone. The 95% interval runs down to about 84%. Ask how varied the tasks are, whether they match real use, how severe a failure is, and whether safety was tested.
</details>

<details><summary>Your judge is 95% accurate. Is that good?</summary>

It depends on the balance. If 95% of outputs are good, always answering "pass" scores the same. Ask for TPR and TNR on held-out human labels.
</details>

<details><summary>An eval score dropped overnight and nobody changed the code. What do you do?</summary>

Check infrastructure errors first, then the model version, data and grader. Read failing traces, rerun the old configuration, and compare the same tasks. Do not just rerun until it passes.
</details>

<details><summary>How do you test for prompt injection?</summary>

Place attacks where the agent reads untrusted content, and check the actions taken, not only the reply. Run several trials, measure normal task success too, and confirm that code limits hold when the model is fooled.
</details>

**Design exercise:** "Design the quality strategy for an agent that can issue refunds." Cover risks, tasks, environment, graders, trials, release gate, monitoring and rollback. Practice explaining it in 15 minutes.

**Bring a story** about a time an eval or test gave the wrong answer, and how you found out.

## 10.3 Resume wording

Describe what you built and what it changed. Use only numbers you can defend.

| Instead of | Write |
|---|---|
| "Used AI for testing" | "Reviewed AI-generated API tests with mutation testing and removed those that could not detect a fault" |
| "Tested chatbot" | "Built a [N]-case eval set from real transcripts and added it as a CI gate for prompt changes" |
| "Familiar with LLM evals" | "Validated an LLM judge against [N] human labels and reported TPR and TNR" |

## 10.4 Where this can lead

AI quality lead, evals or AI platform engineer, applied AI engineer, AI red teamer, or forward deployed engineer. The last one mixes customer work with engineering, and evals are useful there because someone has to define what "working" means for each customer.

## 10.5 Common mistakes

- Collecting courses and never building anything
- Learning five tools before reading 50 transcripts
- Trusting a judge nobody checked
- Presenting benchmark scores as product quality
- Dropping classic testing skills, which are your advantage
