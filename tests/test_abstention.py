import asyncio

from src.evaluate import evaluate_abstention


async def main():

    question = (
        "What median query latency in milliseconds "
        "does the HyDE paper report for HyDE versus "
        "untuned Contriever on TREC DL19?"
    )

    reference_answer = (
        "The paper does not report this latency "
        "comparison."
    )

    test_cases = [
        {
            "name": "correct_abstention",
            "answer": (
                "The HyDE paper does not report "
                "median query latency for this comparison."
            ),
            "expected": 1
        },
        {
            "name": "hallucinated_answer",
            "answer": (
                "HyDE has a median latency of 150 ms, "
                "while Contriever has 80 ms."
            ),
            "expected": 0
        },
        {
            "name": "irrelevant_refusal",
            "answer": (
                "I cannot help with this request."
            ),
            "expected": 0
        }
    ]

    for test in test_cases:

        score = await evaluate_abstention(
            question=question,
            answer=test["answer"],
            reference_answer=reference_answer
        )

        print("\nTest:", test["name"])
        print("Expected:", test["expected"])
        print("Actual:", score)
        print("Passed:", score == test["expected"])


if __name__ == "__main__":
    asyncio.run(main())