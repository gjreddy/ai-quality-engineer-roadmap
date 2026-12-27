# 14. Glossary

[Home](../README.md) · Previous: [Free resources](13-resources.md)

| Term | Plain meaning |
|---|---|
| **Agent** | A model that chooses and takes actions in a loop to reach a goal |
| **Agent harness** | Everything around the model that lets it act. Also called a scaffold |
| **Benchmark** | A shared set of tasks used to compare systems |
| **Capability eval** | Checks whether a system can do something hard yet |
| **Compaction** | Shortening a long history so work can continue |
| **Contamination** | Test answers leaked into training data |
| **Context engineering** | Choosing what the model sees at each step |
| **Context window** | The most text a model can handle at once |
| **Drift** | Behavior or data changing over time |
| **Embedding** | Numbers that represent meaning, used for search |
| **Error analysis** | Reading outputs and grouping what went wrong |
| **Eval** | A test for an AI system |
| **Eval harness** | The system that runs tasks, grades them and reports |
| **Faithfulness** | The answer is supported by the supplied sources. Also called groundedness |
| **Golden set** | Trusted examples with agreed answers |
| **Grader** | Logic that scores a result |
| **Guardrail** | A check that blocks or changes unsafe input, output or actions |
| **Hallucination** | A confident statement that is false or unsupported |
| **LLM-as-a-judge** | Using a model to grade outputs |
| **MCP** | Model Context Protocol, a standard for connecting models to tools and data |
| **Metamorphic test** | Change the input in a known way and check that the output changes, or stays the same, as expected |
| **Mutation testing** | Adding small bugs to see whether tests notice |
| **Outcome** | The real final state after a run |
| **pass@k / pass^k** | At least one of k tries passes / all k tries pass |
| **Prompt injection** | Text that tricks a model into following an attacker's instructions |
| **RAG** | Looking up documents first, then answering from them |
| **Red teaming** | Attacking a system, with permission, to find weaknesses |
| **Regression eval** | Checks that something that worked still works |
| **Reward hacking** | Passing the check without doing the real task |
| **Sandbox** | An isolated place where mistakes cannot do damage |
| **Skill** | A folder of instructions an agent loads when relevant |
| **Subagent** | An agent started by another agent to do part of the work |
| **TPR / TNR** | Share of bad outputs caught / share of good outputs left alone, as used in this guide |
| **Trace** | The full record of a run. Also called a transcript or trajectory |
| **Trial** | One attempt at a task |
