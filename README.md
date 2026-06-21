# Resource-Constrained Agentic Planning Loop

## Architecture Overview

This project implements a lightweight AI agent that solves tasks through iterative reasoning and tool use while operating under strict resource constraints. The agent maintains a limited budget on LLM calls and cost and uses tools such as code execution and web search to gather information.

The task is to develop an agent capable of working within strict resource constraints imposed by a budget that limits operations to 10 calls to a Language Model (LLM) and a financial ceiling of $0.20 per task. This design will test the agent's efficiency and ability to manage resources wisely while performing various tasks, including web searches, code execution, and the use of a custom tool. The agent's architecture will rely on a planning loop to evaluate progress continually, allowing for reflection and adaptation if it detects inefficiencies or potential spending problems.

---

## Planning Loop

For the planning loop, It will implement the ReAct (Reflect-Act) approach, which allows the agent to dynamically choose the next action based on its current state and previous outcomes. This approach is beneficial because it encourages flexible responses to changing circumstances, prioritizing efficiency and the best use of resources.

The agent uses a ReAct (Reasoning + Acting) planning loop. At each step, the model generates a thought, selects an action, observes the result, and decides whether the task has been completed. ReAct was chosen because it is simple and interpretable.

Its biggest weakness is that the model can repeatedly choose ineffective actions and may fail to recognize when a task has already been solved.

---

## Schema Design

Each iteration maintains the following state:

* task
* thought
* action
* input
* observation
* trace history
* budget usage

Tools return structured dictionaries which are passed back to the LLM together with previous traces. This design makes debugging and reflection easier.

---

## Prompt Strategy

The system prompt enforces:

* one tool call per step
* separation of reasoning and executable input
* budget awareness
* progress checking
* termination when the task is solved

The agent performs reflection after each observation to decide whether further planning is required.

---

## Failure Modes

During testing, the web search tool occasionally returned empty results. This caused the agent to repeatedly invoke the same action and eventually reach the maximum step limit.

Another failure mode occurred when explanations were mixed with executable code, causing syntax errors.

---

## Future Work

Currently, the agent lacks robust success detection and can continue planning after a task has already been solved.

With more development time, I would implement:

* better reflection mechanisms
* tool retry policies
* vector memory
* support for multiple tools per iteration

---

## Running the Project

Clone the repository:

```bash
git clone <repository-url>
cd resource-constrained-agent
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run:

```bash
python3 -m tests.run_tasks
```

---

## Docker

Build:

```bash
docker build -t resource-agent .
```

Run:

```bash
docker run --env-file .env resource-agent
```
