# 6. AI in your current role

[Home](../README.md) · Previous: [Testing AI systems](05-testing-ai-systems.md) · Next: [Security and safety](07-security-and-safety.md)

You do not need a new job title to start. You do need to review AI output more critically than you might expect.

## 6.1 Where it helps

| Task | Value | Your job |
|---|---|---|
| Finding gaps in requirements | High | Decide which questions matter |
| Listing edge cases and test ideas | High | Remove noise, add domain risk |
| Generating test data | High | Check realism; never paste real customer data into unapproved tools |
| Explaining failures and logs | High | Confirm the cause before acting |
| Writing page objects, fixtures, boilerplate | High | Review like any code |
| Writing whole tests | Medium | Check that the assertion can fail |
| Repairing broken locators | Medium | Make sure it did not hide a real bug |
| Deciding if a release is safe | Low | This stays with people |

## 6.2 The main risk: tests that pass and prove nothing

The evidence is worth knowing, because you will be asked about it.

- A study of 86,156 test-file patches written by coding agents found that **80.2% had weak or no explicit checks**. ([All Smoke, No Alarm, 2026](https://arxiv.org/abs/2606.18168))
- Models shown buggy code tend to write tests that **confirm the bug**. Generating tests from a specification instead reduced this. ([ISSTA 2026](https://arxiv.org/abs/2607.22883))
- Some generators keep only passing tests, so they **throw away the ones that found a bug**. ([Mathews and Nagappan](https://arxiv.org/abs/2412.14137))

So:

1. **Generate tests from requirements, not from the implementation.**
2. **Watch each test fail** before you trust it. Break the code on purpose.
3. **Use mutation testing.** It changes the code and checks that tests notice. Try [mutmut](https://github.com/boxed/mutmut) (Python) or [Stryker](https://github.com/stryker-mutator/stryker-js) (JavaScript).
4. **Do not reward coverage alone.** In a Meta study, 277 of 571 generated tests would have been thrown away under a coverage-only rule, although each caught a simulated bug. Engineers who reviewed tests from this system accepted 73%. ([paper](https://arxiv.org/abs/2501.12862))

### Review checklist for AI-written tests

- [ ] The expected value comes from a requirement, not from running the code
- [ ] The test fails when I break the behavior
- [ ] It checks a meaningful result, not just "no error" or "is visible"
- [ ] Mocks have not replaced the thing being tested
- [ ] No fixed sleeps, swallowed errors or conditional assertions
- [ ] It does not duplicate an existing test
- [ ] Existing assertions were not weakened, skipped or deleted

## 6.3 Playwright and AI

Playwright includes three [test agents](https://playwright.dev/docs/test-agents):

| Agent | Does | Review |
|---|---|---|
| **Planner** | Explores the app and writes a Markdown test plan | Missing risks, wrong assumptions |
| **Generator** | Turns the plan into test files | Assertions |
| **Healer** | Runs tests and repairs failures | Did it fix the test, or hide a bug? |

```bash
npx playwright init-agents --loop=vscode
```

Playwright's docs list the other agents that `--loop` supports. For direct browser control, see [Playwright MCP](https://github.com/microsoft/playwright-mcp) and [Playwright CLI](https://github.com/microsoft/playwright-cli).

**Suggested rule:** the healer may propose changes to locators and waits. Any change to an assertion needs a person.

## 6.4 A safe way to start at work

1. **Ask first.** Learn your company's policy on tools and data.
2. **Pick one annoying, low-risk task**, such as failure triage.
3. **Write down the baseline:** time spent, defects missed, rework.
4. **Try it for two weeks**, with a person reviewing everything.
5. **Compare honestly.** Count review time. DORA describes a [verification tax](https://dora.dev/insights/balancing-ai-tensions/), where time saved writing is spent checking.
6. **Share what failed** as well as what worked.

Useful measures: escaped defects, mutation score, flaky rate, time to diagnose, and share of AI tests rejected in review. "Number of tests generated" is not useful.

## 6.5 Prompts to adapt

**Requirements review**

```text
Here is a requirement: <paste>
List ambiguities, missing rules and untestable statements.
For each, write the question I should ask and the risk if nobody asks it.
Do not invent answers. Mark any assumption clearly.
```

**Test design**

```text
Using only this specification, not the code: <paste>
Propose test cases as a table: risk, setup, action, expected result,
and the exact sentence in the specification that supports the expected result.
If the specification does not support one, write "UNSPECIFIED".
```

**Failure triage**

```text
Here is a failing test, its log and the recent diff: <paste>
Give up to three possible causes, ranked. For each, quote the evidence
and name the quickest check that would rule it out.
Do not suggest changing the assertion unless you can show it is wrong.
```

## 6.6 Your bridge to AI quality

These steps turn current work into relevant experience:

1. Volunteer to test the first AI feature your team ships.
2. Build a 30-case eval set for it, or for an internal AI tool.
3. Write your team's instruction file and quality checks for coding agents.
4. Present a short failure analysis to your team.

## 6.7 Learn it free

[Playwright and agentic AI (Test Automation University)](https://testautomationu.applitools.com/playwright-agentic-ai-test-frameworks/chapter3.1.html) · [ISTQB CT-GenAI](https://istqb.org/certifications/gen-ai) (the syllabus is free to read; the exam costs money)
