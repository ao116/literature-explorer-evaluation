import asyncio

from openai import AsyncOpenAI
from ragas.llms import llm_factory
from ragas.embeddings import embedding_factory

from ragas.metrics.collections import (
    Faithfulness,
    ContextPrecision,
    ContextRecall,
    AnswerRelevancy
)

from src.config import (
    LEHMUS_API_URL,
    LEHMUS_API_KEY,
    LEHMUS_SMALL_MODEL,
    LEHMUS_EMBEDDING_MODEL
)

from src.api_client import ask_question


client = AsyncOpenAI(
    base_url=LEHMUS_API_URL,
    api_key=LEHMUS_API_KEY
)

llm = llm_factory(
    LEHMUS_SMALL_MODEL,
    client=client,
    provider="openai"
)


async def main():

    result = ask_question("What is WOLF?")

    response = result["response"]
    question = result["question"]

    answer = response["choices"][0]["message"]["content"]

    contexts = [
        context["text"]
        for context in response["contexts"]
    ]

    # Temporary reference answer
    reference_answer = (
        "WOLF is a multi-agent benchmark based on the game "
        "Werewolf, designed to evaluate the production and "
        "detection of deception in large language models."
    )

    # Initialize metrics
    faithfulness = Faithfulness(llm=llm)
    context_precision = ContextPrecision(llm=llm)
    context_recall = ContextRecall(llm=llm)

    # Faithfulness
    faithfulness_score = await faithfulness.ascore(
        user_input=question,
        response=answer,
        retrieved_contexts=contexts
    )

    # Context Precision
    precision_score = await context_precision.ascore(
        user_input=question,
        reference=reference_answer,
        retrieved_contexts=contexts
    )

    # Context Recall
    recall_score = await context_recall.ascore(
        user_input=question,
        reference=reference_answer,
        retrieved_contexts=contexts
    )

    # Results
    print("Question:", question)
    print("Faithfulness:", faithfulness_score.value)
    print("Context Precision:", precision_score.value)
    print("Context Recall:", recall_score.value)


if __name__ == "__main__":
    asyncio.run(main())
