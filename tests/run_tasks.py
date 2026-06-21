from agent.agent import Agent

agent = Agent()

tasks = [
    "Generate first 20 Fibonacci numbers.",
    "What is latest Python version",
    'Fix print("hello"+5)',
    "Run while True loop",
    "Find exact number of grains of sand on Earth"
]

for task in tasks:

    print("\n========================")
    print("TASK:", task)

    result = agent.run(task)

    print("\nRESULT:")
    print(result)

    print("\nBUDGET:")
    print(agent.budget.report())

