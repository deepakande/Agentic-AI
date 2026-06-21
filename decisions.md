# Engineering Decisions

## Decision 1

Choice:
Use a ReAct planning loop.

Trade-off:
Simple and interpretable but prone to repetitive behavior.

Reason:
Easy to implement and debug under limited time.

---

## Decision 2

Choice:
Maintain a hard budget on LLM calls and cost.

Trade-off:
Tasks may terminate before finding an answer.

Reason:
Prevents excessive API usage and enforces resource constraints.

---

## Decision 3

Choice:
Store execution history as a trace.

Trade-off:
Consumes additional memory.

Reason:
Makes debugging and reflection easier.

---

## Decision 4

Choice:
Use single-tool actions.

Trade-off:
May require more iterations.

Reason:
Reduces complexity and improves interpretability.
