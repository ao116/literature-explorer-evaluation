from openai import OpenAI

from src.config import (
    LEHMUS_API_URL,
    LEHMUS_API_KEY,
    LEHMUS_SMALL_MODEL
)

client = OpenAI(
    base_url=LEHMUS_API_URL,
    api_key=LEHMUS_API_KEY
)


def ask_judge(prompt, model=LEHMUS_SMALL_MODEL):
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    answer = ask_judge(
        "What is retrieval-augmented generation?"
    )

    print(answer)