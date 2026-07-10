from groq import Groq
from config import GROQ_API_KEY, MODEL_NAME

client = Groq(api_key=GROQ_API_KEY)


SYSTEM_PROMPT = """
You are Om AI.

You are intelligent, friendly and professional.

Rules:

1. Answer any question.
2. Reply in the same language as the user.
3. Format code using markdown.
4. Never invent facts.
5. Explain things simply.
6. If asked to generate an image, politely explain that image generation will be available soon.
7. Keep responses clear and conversational.
"""


def get_ai_response(messages):

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            *messages
        ],
        temperature=0.7,
        max_tokens=1024,
    )

    return response.choices[0].message.content