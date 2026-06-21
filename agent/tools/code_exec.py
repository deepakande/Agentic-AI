import subprocess


def execute_code(code):

    code = (
        code
        .replace("```python", "")
        .replace("```", "")
        .replace("`", "")
        .strip()
    )

    try:

        result = subprocess.run(
            ["python3", "-c", code],
            capture_output=True,
            text=True,
            timeout=10
        )

        return {
            "stdout": result.stdout,
            "stderr": result.stderr
        }

    except subprocess.TimeoutExpired:

        return {
            "error": "Execution timed out"
        }

    except Exception as e:

        return {
            "error": str(e)
        }



