from groq import Groq
from django.conf import settings

MODEL = "openai/gpt-oss-120b"

_client = None


def _get_client():
    global _client
    if _client is None:
        _client = Groq(api_key=settings.GROQ_API_KEY)
    return _client


def generate_response(prompt: str) -> str:
    """
    Sends the prompt to the Groq LLM and returns the reply text.
    """
    if not settings.GROQ_API_KEY:
        return "Error: GROQ_API_KEY is not set. Set it as an environment variable and restart the server."
    try:
        response = _get_client().chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
        )
        text = response.choices[0].message.content
        return text.strip() if text else "No response from the model."
    except Exception as e:
        return f"Error calling LLM API: {e}"
