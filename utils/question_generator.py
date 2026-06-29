import json
from utils.groq_client import client


def generate_questions(subject, difficulty):

    prompt = f"""
Generate 10 MCQ questions.

Subject: {subject}

Difficulty: {difficulty}

Return ONLY JSON.

Format:

[
    {{
        "question":"...",
        "options":["A","B","C","D"],
        "answer":"...",
        "hint":"..."
    }}
]
"""

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.7
    )

    text = response.choices[0].message.content

    return json.loads(text)