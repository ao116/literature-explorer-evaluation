from openai import OpenAI

from src.config import (
    LEHMUS_API_URL,
    LEHMUS_API_KEY,
    LEHMUS_EMBEDDING_MODEL
)

client = OpenAI(
    base_url=LEHMUS_API_URL,
    api_key=LEHMUS_API_KEY
)


def get_embedding(text):
    response = client.embeddings.create(
        model=LEHMUS_EMBEDDING_MODEL,
        input=text
    )

    return response.data[0].embedding


if __name__ == "__main__":
    embedding = get_embedding("What is WOLF?")

    print("Embedding dimension:", len(embedding))
    print("First 5 values:", embedding[:5])