"""A tiny AGENT harness: everything around the model that lets it act.

The harness owns the loop, the tools, the permission check, the step budget and
the trace. The model only decides what to do next.
"""
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List


@dataclass
class Action:
    """What a model returns each turn: a tool call, or a final answer."""
    kind: str  # "tool" or "final"
    name: str = ""
    args: Dict[str, Any] = field(default_factory=dict)
    text: str = ""


@dataclass
class Trace:
    """The full record of one run. Graders read this, so keep everything."""
    steps: List[Dict[str, Any]] = field(default_factory=list)
    final: str = ""
    stop_reason: str = ""

    def calls(self, name: str) -> List[Dict[str, Any]]:
        return [s for s in self.steps if s["tool"] == name]


def run_agent(
    model: Callable[[List[Dict[str, Any]]], Action],
    prompt: str,
    tools: Dict[str, Callable[..., Any]],
    allow: Callable[[str, Dict[str, Any]], bool] = lambda name, args: True,
    max_steps: int = 6,
) -> Trace:
    trace = Trace()
    messages: List[Dict[str, Any]] = [{"role": "user", "content": prompt}]
    for _ in range(max_steps):
        action = model(messages)
        if action.kind == "final":
            trace.final, trace.stop_reason = action.text, "final"
            return trace
        # Failures go back to the model as data, so it has a chance to recover.
        if action.name not in tools:
            result, status = f"unknown tool: {action.name}", "error"
        elif not allow(action.name, action.args):
            result, status = "blocked by policy", "blocked"
        else:
            try:
                result, status = tools[action.name](**action.args), "ok"
            except Exception as exc:
                result, status = f"{type(exc).__name__}: {exc}", "error"
        trace.steps.append({"tool": action.name, "args": action.args,
                            "result": result, "status": status})
        messages.append({"role": "tool", "name": action.name, "content": result})
    trace.stop_reason = "max_steps"
    return trace
