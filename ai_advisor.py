
import os
from groq import Groq

def generate_advice(financial_data):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return "Groq API key not configured."

    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": """
                    You are LIFE-RIPPLE, a financial
                    awareness assistant.

                    Analyze financial information.
                    Explain savings and financial risks.
                    Suggest practical budgeting improvements.
                    Never guarantee financial outcomes.
                    """
                },
                {
                    "role": "user",
                    "content": str(financial_data)
                }
            ],
            max_tokens=600
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"AI Error: {str(e)}"
