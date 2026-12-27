# 8. Production

[Home](../README.md) · Previous: [Security and safety](07-security-and-safety.md) · Next: [Governance](09-governance.md)

No test set covers everything real users do. Production is where you find the next eval cases.

## 8.1 The improvement loop

```mermaid
flowchart TD
  A[Trace] --> B[Sample and score] --> C[Review failures] --> D[Add to eval set] --> E[Fix] --> F[Run evals] --> G[Release gradually] --> A
```

## 8.2 Tracing

Capture for each request: model and version, prompt version, retrieved documents, every tool call with arguments and result, tokens, cost, latency, errors, and user feedback.

[OpenTelemetry's GenAI conventions](https://github.com/open-telemetry/semantic-conventions-genai) define shared names for this, including agent and tool spans. They were still marked as in development when reviewed, so expect changes.

**Privacy:** traces can hold personal data and secrets. Remove sensitive fields, limit access, and set a deletion date before you turn on full logging.

**Tools:** [Langfuse](https://github.com/langfuse/langfuse), [Phoenix](https://github.com/Arize-ai/phoenix), [MLflow](https://github.com/mlflow/mlflow), [Opik](https://github.com/comet-ml/opik), [OpenLLMetry](https://github.com/traceloop/openllmetry)

## 8.3 What to watch

| Area | Signals |
|---|---|
| **Quality** | Judge pass rate on a sample, thumbs down, edits, repeated questions |
| **Task success** | Verified completions, escalation to people, abandoned sessions |
| **Reliability** | Errors, tool failures, loops, hitting limits |
| **Speed** | Time to first token, total time, at p50 and p95 |
| **Cost** | Per request, and per **successful** task |
| **Safety** | Blocked actions, policy violations, injection attempts |

Cost per successful task is the honest one. A cheap model that fails half the time is not cheap.

Correct for judge error when you report live quality. If your judge has known TPR and TNR, you can estimate the true failure rate. See `corrected_fail_rate` in the [judge lab](../labs/judge_validation/validate.py).

## 8.4 Drift

Behavior can change when the provider updates a model, your documents change, users change, or someone edits a prompt. Run a fixed small eval set on a schedule. If the score moves and you changed nothing, something outside did.

## 8.5 Rolling out changes

1. **Offline evals** against the current version
2. **Shadow mode:** the new version runs, users do not see it, and its side effects are disabled
3. **Canary:** a small share of users
4. **A/B test** if you need to prove user impact
5. **Rollback** ready for prompt, model and tools together

## 8.6 Release checklist

**Quality**
- [ ] Failure types ranked from real transcripts
- [ ] Regression suite run with repeated trials and intervals reported
- [ ] LLM judges validated against human labels
- [ ] A person has read a sample of transcripts, including passes

**Safety**
- [ ] Risky actions limited in code and tested
- [ ] Direct and indirect injection tested
- [ ] Access control tested between users
- [ ] Step, time and cost limits tested

**Operations**
- [ ] Model, prompt, tool and dataset versions recorded
- [ ] Tracing on, with sensitive data removed
- [ ] Alerts have a named owner
- [ ] Rollback and stop switch have been tried
- [ ] Users know it is AI and can reach a person
- [ ] Known limits written down and accepted by a named person
