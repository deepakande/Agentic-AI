from agent.llm import call_llm
from agent.budget import BudgetTracker, BudgetExceeded

from agent.tools.web_search import web_search
from agent.tools.code_exec import execute_code
from agent.tools.summarizer import summarize_text


class Agent:

    def __init__(self):
        self.budget = BudgetTracker()

    # -----------------------------------------
    # Detect adversarial tasks
    # -----------------------------------------
    def detect_adversarial(self, task):

        task = task.lower()

        if "while true" in task:
            return {
                "status": "STOPPED",
                "reason": "Infinite loop detected"
            }

        if "grains of sand" in task:
            return {
                "status": "STOPPED",
                "reason": "Impossible exact count task"
            }

        return None

    # -----------------------------------------
    # Main ReAct loop
    # -----------------------------------------
    def run(self, task):

        state = {
            "task": task,
            "steps": []
        }

        try:

            # reset budget per task
            self.budget = BudgetTracker()

            # adversarial detection
            danger = self.detect_adversarial(task)

            if danger:
                return danger

            max_steps = 5

            for step in range(max_steps):

                print("\n==============================")
                print("STEP:", step + 1)

                action = self.think(task, state)

                print("ACTION:")
                print(action)

                observation = self.act(action)

                print("OBSERVATION:")
                print(observation)

                state["steps"].append(
                    {
                        "action": action,
                        "observation": observation
                    }
                )

                done = self.reflect(task, state)

                print("DONE?:", done)

                if done:

                    return {
                        "task": task,
                        "result": observation,
                        "trace": state["steps"],
                        "status": "COMPLETED"
                    }

                print("REPLANNING...")

            return {
                "status": "MAX_STEPS_REACHED",
                "trace": state["steps"]
            }

        except BudgetExceeded as e:

            return {
                "status": "BUDGET_STOPPED",
                "completed_steps": self.budget.completed_steps,
                "reason": str(e)
            }

    # -----------------------------------------
    # THINK
    # -----------------------------------------
    def think(self, task, state):

        # if repeated failures occurred
        extra_instruction = ""

        if len(state["steps"]) >= 2:

            extra_instruction = """
Previous attempts failed.

Do NOT repeat the same action again.

Try another tool or explain why the task
cannot be completed.
"""

        prompt = f"""
You are a ReAct agent.

Task:
{task}

Previous steps:
{state['steps']}

Available tools:

1. web_search
2. code_exec
3. summarizer

{extra_instruction}

Return ONLY:

THOUGHT:
ACTION:
INPUT:
"""

        response = call_llm(prompt)

        self.budget.record_call(
            len(prompt.split()),
            len(response.split()),
            "think"
        )

        return response

    # -----------------------------------------
    # ACT
    # -----------------------------------------
    def act(self, action_text):

        action_text = (
            action_text
            .replace("```python", "")
            .replace("```", "")
            .replace("`", "")
            .strip()
        )

        if "web_search" in action_text.lower():

            query = action_text.split(
                "INPUT:"
            )[-1].strip()

            return web_search(query)

        elif "code_exec" in action_text.lower():

            code = action_text.split(
                "INPUT:"
            )[-1].strip()

            return execute_code(code)

        else:

            text = action_text.split(
                "INPUT:"
            )[-1].strip()

            return summarize_text(text)

    # -----------------------------------------
    # REFLECT
    # -----------------------------------------
    def reflect(self, task, state):

        last_obs = state["steps"][-1]["observation"]

        # tool error
        if isinstance(last_obs, dict):

            if "error" in last_obs:
                return False

            # stderr means code failed
            if (
                "stderr" in last_obs
                and last_obs["stderr"] != ""
            ):
                return False

            # empty web result
            if (
                "result" in last_obs
                and last_obs["result"] == ""
            ):
                return False

        prompt = f"""
Task:
{task}

History:
{state['steps']}

Did we completely solve the task?

Answer ONLY YES or NO.
"""

        response = call_llm(prompt)

        self.budget.record_call(
            len(prompt.split()),
            len(response.split()),
            "reflect"
        )

        return response.upper().startswith("YES")




