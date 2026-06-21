class BudgetExceeded(Exception):
    pass


class BudgetTracker:

    def __init__(self):
        self.max_calls = 10
        self.max_cost = 0.20

        self.calls_used = 0
        self.cost_used = 0.0
        self.completed_steps = []

    def record_call(self, input_tokens, output_tokens, step):

        cost = ((input_tokens + output_tokens) / 1000) * 0.01

        if self.calls_used >= self.max_calls:
            raise BudgetExceeded("LLM Call Limit Exceeded")

        if self.cost_used + cost > self.max_cost:
            raise BudgetExceeded("Cost Limit Exceeded")

        self.calls_used += 1
        self.cost_used += cost
        self.completed_steps.append(step)

    def report(self):

        return {
            "calls_used": self.calls_used,
            "cost_used": round(self.cost_used, 4),
            "steps": self.completed_steps
        }