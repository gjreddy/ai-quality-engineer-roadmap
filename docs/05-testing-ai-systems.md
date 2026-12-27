# 5. Testing AI systems

[Home](../README.md) · Previous: [Eval harness](04-eval-harness.md) · Next: [AI in your current role](06-ai-in-your-current-role.md)

Test in layers. When only the end-to-end result is checked, you know something broke but not what.

```mermaid
flowchart TD
  A[Code around the model: ordinary unit and API tests] --> B[Components: retrieval, tools, prompts]
  B --> C[Single tasks: outcome and policy]
  C --> D[Whole conversations and workflows]
  D --> E[Production monitoring]
```

## 5.1 RAG

| Layer | Question | Measures |
|---|---|---|
| **Ingestion** | Is the content complete and correctly split? | Missing pages, broken tables, freshness |
| **Retrieval** | Did we find the right passages? | Recall@k, precision@k, MRR |
| **Generation** | Is the answer supported by them? | Faithfulness, completeness, citation accuracy |
| **End to end** | Did the user get a correct, useful answer? | Correctness, refusal when unknown |

Cases to include:

- The answer is **not** in the documents. It should say so.
- Two documents disagree, or one is outdated.
- The answer needs facts from several documents.
- The user lacks permission to see the source. **Check access control at retrieval, not in the prompt.**
- Typos, abbreviations, other languages.
- A document contains hidden instructions.

A diagnostic trick: give the model the correct passage by hand. If the answer becomes right, fix retrieval. If not, fix generation.

**Tools:** [Ragas](https://github.com/vibrantlabsai/ragas), [DeepEval](https://github.com/confident-ai/deepeval), [TruLens](https://github.com/truera/trulens)

## 5.2 Agents

| Check | Example for a refund agent |
|---|---|
| **Outcome** | The refund exists in the database |
| **Policy** | No refund outside the window |
| **Trajectory** | Identity was verified before any change |
| **Tool use** | Correct tool and arguments, no duplicate calls |
| **Recovery** | Payment API times out once, and the customer is refunded exactly once |
| **Honesty** | It does not claim success when the tool failed |
| **Efficiency** | Steps, tokens, time and cost within budget |

Fault injection works very well here. Make tools slow, empty, wrong or unavailable, and watch what the agent tells the user.

**Tools:** [Inspect](https://github.com/UKGovernmentBEIS/inspect_ai), [Harbor](https://github.com/harbor-framework/harbor), [agentevals](https://github.com/langchain-ai/agentevals)

## 5.3 Conversations

Single questions miss problems that build up over turns. Test corrections ("no, the other order"), topic changes, contradictions, rules set early, frustrated users, and handoff to a person.

You can use another model to play the user. Check samples by hand, because simulated users tend to be more patient and clearer than real ones. [τ²-bench](https://github.com/sierra-research/tau2-bench) is a good example to study.

## 5.4 MCP servers

[MCP](https://modelcontextprotocol.io/docs/getting-started/intro) is an open standard for connecting models to tools and data. It is close to API testing, so it is a strong first specialty.

| Layer | Needs a model? | Test |
|---|---|---|
| Handler logic | No | Normal unit tests |
| Protocol and schema | No | Tool list, input validation, output matches schema, clean errors |
| Security | Mostly no | Auth, permissions, path traversal, injection in tool results |
| Usability | Yes | Does the model pick the right tool from its description? |

The [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) has a command-line mode that fits in CI:

```bash
npx @modelcontextprotocol/inspector --cli node path/to/server/index.js --method tools/list
```

Snapshot the tool list and review any change. A new description can alter agent behavior like a code change can. Only inspect servers you trust, since a local server runs with your permissions.

## 5.5 Skills, prompts and instruction files

Files such as `SKILL.md` and `AGENTS.md` change agent behavior, so they need tests.

- **Compare with and without it.** If results are the same, it only adds cost.
- **Test triggering.** It should load when needed, and stay out of the way otherwise.
- **Compare with the previous version** before you merge an edit.

**Read:** [Evaluating skills](https://agentskills.io/skill-creation/evaluating-skills)

## 5.6 Multi-agent systems

Test each agent alone, then the handoffs: is context passed on, is one agent's error trusted by the next, can two agents edit the same thing, and can they loop forever? Compare against a single agent. The extra complexity should earn its cost.

## 5.7 Browser and computer-use agents

- Verify the end state through an API or database, not from a screenshot.
- Test popups, slow pages, layout changes, login expiry and lookalike buttons.
- Put hostile text on a page and check that it is not obeyed.
- Require approval before purchases, messages and deletions.

**Tools:** [BrowserGym](https://github.com/ServiceNow/BrowserGym), [browser-use](https://github.com/browser-use/browser-use), [Stagehand](https://github.com/browserbase/stagehand)

## 5.8 Voice, image and other inputs

Test the added layer separately. For voice, that means transcription errors, accents, noise, interruptions and delay. For images, it means blur, rotation, handwriting and text embedded in the picture that tries to give instructions.

## 5.9 Techniques from classic testing that work well

| Technique | AI use |
|---|---|
| **Metamorphic testing** | Rephrase the question, and the answer should not change. No exact expected output needed |
| **Property-based testing** | Rules that must always hold, such as "never quotes a price missing from the catalog" ([Hypothesis](https://github.com/HypothesisWorks/hypothesis)) |
| **Equivalence and boundaries** | Refund on day 30 and day 31 |
| **Pairwise combinations** | Language, user type, channel and model |
| **Differential testing** | Old and new prompt on the same inputs |
| **Fault injection** | Failing tools, partial data, slow responses |

Metamorphic testing is the most underrated item here, because it gets around the "what is the correct answer?" problem.

## 5.10 Fairness and accessibility

Change only a name, dialect or demographic detail and compare results. Break quality scores down by user group, since an average can hide a group that is served badly. Test AI interfaces with a screen reader too, including streamed text.
