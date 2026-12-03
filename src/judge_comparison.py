import asyncio
import argparse
import hashlib
import json
import math
import traceback

from pathlib import Path

from src.batch_evaluate import load_dataset
from src.cache import load_cache
from src.evaluate import evaluate_question

from src.config import (
    LEHMUS_SMALL_MODEL,
    LEHMUS_LARGE_MODEL,
    LEHMUS_EMBEDDING_MODEL
)


DATASET_PATH = Path("data/reviewed_test_set.json")

RESULTS_DIR = Path("results/judge_comparison")
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

EXPERIMENT_VERSION = "1.0"

SELECTED_QUESTIONS = [
    "Q001",
    "Q005",
    "Q016",
    "Q017",
    "Q021",
    "Q026",
    "Q028",
    "Q033",
    "Q047",
    "Q048"
]

REPEAT_QUESTIONS = [
    "Q028",
    "Q047"
]

JUDGES = {
    "small": LEHMUS_SMALL_MODEL,
    "large": LEHMUS_LARGE_MODEL
}


def get_result_path(
    item,
    raw_response,
    judge_name,
    judge_model,
    run_number
):
    evaluation_input = {
        "item": item,
        "response": raw_response,
        "judge_model": judge_model,
        "embedding_model": LEHMUS_EMBEDDING_MODEL,
        "max_tokens": 4096,
        "run_number": run_number,
        "experiment_version": EXPERIMENT_VERSION
    }

    serialized = json.dumps(
        evaluation_input,
        sort_keys=True,
        ensure_ascii=False
    )

    key = hashlib.sha256(
        serialized.encode("utf-8")
    ).hexdigest()

    filename = (
        f"{item['id']}_{judge_name}_"
        f"run{run_number}_{key}.json"
    )

    return RESULTS_DIR / filename


async def evaluate_with_judge(
    item,
    judge_name,
    run_number=1
):
    judge_model = JUDGES[judge_name]

    if not judge_model:
        raise ValueError(
            f"Missing configuration for {judge_name} judge"
        )

    question = item["question"]

    # Only use existing LiteratureExplorer responses
    cached_result = load_cache(question)

    if cached_result is None:
        raise ValueError(
            f"No cached response for {item['id']}"
        )

    response = cached_result["response"]

    result_path = get_result_path(
        item=item,
        raw_response=response,
        judge_name=judge_name,
        judge_model=judge_model,
        run_number=run_number
    )

    # Skip completed evaluations
    if result_path.exists():
        print(
            "Judge evaluation already completed",
            flush=True
        )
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
        reference_answer=item["reference_answer"],
        question_type=item["question_type"],
        judge_model=judge_model
    )

    # Validate metric scores
    for metric, score in scores.items():
        if score is None or not math.isfinite(score):
            raise ValueError(
                f"Invalid score for {metric}: {score}"
            )

    evaluation_result = {
        "id": item["id"],
        "question_type": item["question_type"],
        "question": question,
        "reference_answer": item["reference_answer"],
        "generated_answer": answer,
        "retrieved_contexts": response["contexts"],
        "judge_name": judge_name,
        "judge_model": judge_model,
        "embedding_model": LEHMUS_EMBEDDING_MODEL,
        "max_tokens": 4096,
        "run_number": run_number,
        "experiment_version": EXPERIMENT_VERSION,
        "scores": scores
    }

    # Save atomically to avoid incomplete result files
    temp_path = result_path.with_suffix(".tmp")

    with open(
        temp_path,
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            evaluation_result,
            file,
            indent=2,
            ensure_ascii=False,
            allow_nan=False
        )

    temp_path.replace(result_path)

    print("Scores:", scores, flush=True)


async def main(
    question_ids=None,
    judge=None,
    include_repeats=False
):
    items = load_dataset(DATASET_PATH)

    items_by_id = {
        item["id"]: item
        for item in items
    }

    selected_ids = (
        question_ids
        if question_ids is not None
        else SELECTED_QUESTIONS
    )

    selected_judges = (
        [judge]
        if judge is not None
        else list(JUDGES.keys())
    )

    tasks = []

    # Inter-model comparison
    for question_id in selected_ids:

        if question_id not in items_by_id:
            raise ValueError(
                f"Unknown question ID: {question_id}"
            )

        for judge_name in selected_judges:
            tasks.append(
                (question_id, judge_name, 1)
            )

    # Intra-model stability
    if include_repeats and "small" in selected_judges:
        for question_id in REPEAT_QUESTIONS:
            if question_id in selected_ids:
                tasks.append(
                    (question_id, "small", 2)
                )

    failed_tasks = []

    for index, task in enumerate(tasks, start=1):

        question_id, judge_name, run_number = task

        print(
            f"\n[{index}/{len(tasks)}] "
            f"{question_id} | "
            f"Judge: {judge_name} | "
            f"Run: {run_number}",
            flush=True
        )

        try:
            await evaluate_with_judge(
                item=items_by_id[question_id],
                judge_name=judge_name,
                run_number=run_number
            )

        except Exception as error:

            print(
                f"Evaluation failed: "
                f"{type(error).__name__}",
                flush=True
            )

            traceback.print_exc()

            failed_tasks.append({
                "id": question_id,
                "judge": judge_name,
                "run_number": run_number
            })

    print("\nJudge comparison finished")

    print("Total evaluations:", len(tasks))

    print(
        "Successful or cached:",
        len(tasks) - len(failed_tasks)
    )

    print("Failed:", len(failed_tasks))

    print("Failed tasks:", failed_tasks)


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--questions",
        nargs="+",
        default=None
    )

    parser.add_argument(
        "--judge",
        choices=["small", "large"],
        default=None
    )

    parser.add_argument(
        "--include-repeats",
        action="store_true"
    )

    args = parser.parse_args()

    asyncio.run(
        main(
            question_ids=args.questions,
            judge=args.judge,
            include_repeats=args.include_repeats
        )
    )