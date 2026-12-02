
import asyncio
import argparse
import hashlib
import json
import math
import traceback
from pathlib import Path

from src.api_client import ask_question
from src.evaluate import evaluate_question

from src.config import (
    LEHMUS_SMALL_MODEL,
    LEHMUS_EMBEDDING_MODEL
)


RESULTS_DIR = Path("results/evaluations")
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

EVALUATION_VERSION = "2.0"


def load_dataset(path):
    with open(path, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    return dataset["items"]


def get_result_path(item, raw_response):

    evaluation_input = {
        "item": item,
        "response": raw_response,
        "judge_model": LEHMUS_SMALL_MODEL,
        "embedding_model": LEHMUS_EMBEDDING_MODEL,
        "evaluation_version": EVALUATION_VERSION
    }

    serialized = json.dumps(
        evaluation_input,
        sort_keys=True,
        ensure_ascii=False
    )

    key = hashlib.sha256(
        serialized.encode("utf-8")
    ).hexdigest()

    return RESULTS_DIR / f"{item['id']}_{key}.json"


async def evaluate_item(item):

    question = item["question"]
    question_type = item["question_type"]
    reference_answer = item["reference_answer"]

    result = ask_question(question)
    response = result["response"]

    result_path = get_result_path(item, response)

    if result_path.exists():
        print("Evaluation already completed")
        return

    answer = response["choices"][0]["message"]["content"]

    contexts = [
        context["text"]
        for context in response["contexts"]
    ]

    scores = await evaluate_question(
        question=question,
        answer=answer,
        contexts=contexts,
        reference_answer=reference_answer,
        question_type=question_type
    )

    for metric, score in scores.items():
        if score is None or not math.isfinite(score):
            raise ValueError(f"Invalid score: {metric}")

    expected_filenames = sorted({
        Path(evidence["archive_member"]).name
        for evidence in item.get("evidence", [])
        if evidence.get("archive_member")
    })

    evaluation_result = {
        "id": item["id"],
        "question_type": question_type,
        "question": question,
        "reference_answer": reference_answer,
        "generated_answer": answer,
        "expected_sources": item["source_documents"],
        "expected_source_ids": item.get(
            "source_document_ids", []
        ),
        "expected_filenames": expected_filenames,
        "paraphrase_of": item.get("paraphrase_of"),
        "retrieved_contexts": response["contexts"],
        "latency_seconds": result["latency_seconds"],
        "usage": response.get("usage", {}),
        "judge_model": LEHMUS_SMALL_MODEL,
        "embedding_model": LEHMUS_EMBEDDING_MODEL,
        "evaluation_version": EVALUATION_VERSION,
        "scores": scores
    }

    temp_path = result_path.with_suffix(".tmp")

    with open(temp_path, "w", encoding="utf-8") as file:
        json.dump(
            evaluation_result,
            file,
            indent=2,
            ensure_ascii=False,
            allow_nan=False
        )

    temp_path.replace(result_path)

    print("Scores:", scores)


async def main(dataset_path, limit=None, question_type=None):

    items = load_dataset(dataset_path)

    if question_type is not None:
        items = [
            item for item in items
            if item["question_type"] == question_type
        ]

    if limit is not None:
        items = items[:limit]

    failed_questions = []

    for index, item in enumerate(items, start=1):

        print(f"\n[{index}/{len(items)}] {item['id']}")
        print("Category:", item["question_type"])
        print(item["question"])

        try:
            await evaluate_item(item)

        except Exception as error:
            print(
                f"Evaluation failed: "
                f"{type(error).__name__}",
                flush=True
            )

            traceback.print_exc()

            failed_questions.append(item["id"])

    print("\nEvaluation finished")
    print("Total questions:", len(items))
    print("Successful:", len(items) - len(failed_questions))
    print("Failed:", len(failed_questions))
    print("Failed question IDs:", failed_questions)


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--dataset",
        default="data/reviewed_test_set.json"
    )

    parser.add_argument(
        "--limit",
        type=int,
        default=None
    )

    parser.add_argument(
        "--question-type",
        type=str,
        default=None
    )

    args = parser.parse_args()

    asyncio.run(
        main(
            args.dataset,
            args.limit,
            args.question_type
        )
    )
