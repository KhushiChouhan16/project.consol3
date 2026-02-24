import requests

# Ollama local endpoint
OLLAMA_URL = "http://localhost:11434/api/generate"

# Change model here if needed (llama3, mistral, etc.)
MODEL_NAME = "gemma3:4b"


def generate_sql(question: str) -> str:
    """
    Converts natural language input into SQL code
    using a locally running Ollama model.
    """

    prompt = f"""
You are a professional SQL code generator.

Your task:
Convert natural language instructions into valid SQL code.

Rules:
- Generate syntactically correct SQL.
- You may generate CREATE, INSERT, SELECT, UPDATE, DELETE.
- Do NOT explain anything.
- Do NOT add comments.
- Return ONLY SQL code.

User Request:
{question}

SQL:
"""

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )

        if response.status_code == 200:
            result = response.json().get("response", "").strip()

            # Clean extra whitespace if model adds anything weird
            return result

        else:
            return f"Error: Ollama returned status {response.status_code}"

    except requests.exceptions.ConnectionError:
        return "Error: Could not connect to Ollama. Make sure it is running."

    except requests.exceptions.Timeout:
        return "Error: Request timed out."

    except Exception as e:
        return f"Unexpected error: {str(e)}"
