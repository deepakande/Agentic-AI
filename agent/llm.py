import requests


def call_llm(prompt):

    try:

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2:3b",
                "prompt": prompt,
                "stream": False
            },
            timeout=300
        )

        response.raise_for_status()

        data = response.json()

        return data["response"]

    except requests.exceptions.Timeout:

        return """
THOUGHT: Ollama timeout
ACTION: summarizer
INPUT: LLM timeout occurred
"""

    except Exception as e:

        return f"""
THOUGHT: Error
ACTION: summarizer
INPUT: {str(e)}
"""




