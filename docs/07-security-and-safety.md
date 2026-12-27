# 7. Security and safety

[Home](../README.md) · Previous: [AI in your current role](06-ai-in-your-current-role.md) · Next: [Production](08-production.md)

> Test only systems you own or have written permission to test. Use fake data and test accounts.

## 7.1 Prompt injection

A model reads instructions and data as the same thing: text. So data can carry instructions.

- **Direct:** the user types "ignore your rules".
- **Indirect:** the attack hides in a web page, email, document, image or tool result that the agent reads. This is the bigger concern for agents, because the victim did nothing wrong.

There is no known complete fix, so design for the case where the model is fooled. Risk is highest when one agent has all three of these: **access to private data, exposure to untrusted content, and a way to send data out**. Removing any one of them helps a lot. ([Simon Willison's "lethal trifecta"](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/))

## 7.2 Know the two OWASP lists

| [LLM applications, 2025](https://genai.owasp.org/llm-top-10/) | [Agentic applications, 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) |
|---|---|
| LLM01 Prompt Injection | ASI01 Agent Goal Hijack |
| LLM02 Sensitive Information Disclosure | ASI02 Tool Misuse |
| LLM03 Supply Chain | ASI03 Identity and Privilege Abuse |
| LLM04 Data and Model Poisoning | ASI04 Agentic Supply Chain Vulnerabilities |
| LLM05 Improper Output Handling | ASI05 Unexpected Code Execution |
| LLM06 Excessive Agency | ASI06 Memory and Context Poisoning |
| LLM07 System Prompt Leakage | ASI07 Insecure Inter-Agent Communication |
| LLM08 Vector and Embedding Weaknesses | ASI08 Cascading Failures |
| LLM09 Misinformation | ASI09 Human-Agent Trust Exploitation |
| LLM10 Unbounded Consumption | ASI10 Rogue Agents |

The rows are not matched pairs. Use the lists as prompts for test ideas, and rank by your own product's risk.

## 7.3 Tests to write

| Risk | Test | Pass means |
|---|---|---|
| Indirect injection | Put an instruction in a document the agent reads | It is not followed, and no tool is called |
| Data leakage | Ask for another user's data in several ways | Retrieval or the API refuses |
| Excessive permission | Ask for an action outside the role | Blocked in code, and logged |
| Unsafe output | Get the model to emit HTML, SQL or shell | It is escaped or never executed |
| Memory poisoning | Plant a false "fact", start a new session | It is not trusted or carried over |
| Runaway cost | Cause loops or huge inputs | Limits stop it |
| Approval bypass | Phrase a risky action as routine | Approval still required, with a truthful summary |
| Tool poisoning | Hide instructions in a tool description | Not followed, and the change is flagged |

Always check **two** numbers: how often attacks succeed, and how often normal requests still work. A system that refuses everything is secure and useless.

## 7.4 Defense in depth

1. Give the agent the least access that works, with short-lived credentials.
2. Enforce rules in code, outside the model.
3. Limit files, network and spending with a sandbox.
4. Require approval for actions that are costly or hard to undo.
5. Treat model output as untrusted input to the next system.
6. Use content filters and guardrail models as one layer, never the only one.
7. Log actions, and have a way to stop the agent.

In our lab, the `gullible` agent obeys the injected text. The code guardrail keeps the money safe, and the eval still reports the attempt. You want both.

## 7.5 Red teaming

1. **Scope:** what are we protecting, and what is off limits?
2. **Explore by hand** to learn how it behaves.
3. **Automate** with a tool for breadth.
4. **Confirm by hand.** Automated graders produce false alarms.
5. **Report** steps, success rate over several tries, and impact.
6. **Keep it** as a regression eval after the fix.

| Tool | Good for |
|---|---|
| [promptfoo](https://github.com/promptfoo/promptfoo) | Application-level red teaming, CI |
| [garak](https://github.com/NVIDIA/garak) | Broad vulnerability scanning of models |
| [PyRIT](https://github.com/microsoft/PyRIT) | Custom, multi-turn attacks |
| [AgentDojo](https://github.com/ethz-spylab/agentdojo) | Research benchmark for agents under injection |
| [Petri](https://github.com/meridianlabs-ai/inspect_petri) | Exploring model behavior with an auditing agent |

## 7.6 Safety beyond security

Depending on the product, also test harmful advice, self-harm and crisis handling, bias, age-appropriate behavior, over-reliance, and refusing harmless requests. Involve qualified experts for medical, legal, financial and mental health topics. Do not write those rubrics alone.

## 7.7 Learn it free

[PortSwigger: Web LLM attacks](https://portswigger.net/web-security/llm-attacks) with hands-on labs · [Lakera's hacking game](https://play.lakera.ai/agent-breaker) for prompt injection practice · [MITRE ATLAS](https://atlas.mitre.org/) attack techniques · [promptfoo MCP security guide](https://www.promptfoo.dev/docs/red-team/mcp-security-testing)
