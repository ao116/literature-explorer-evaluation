import json
from pathlib import Path

import pandas as pd

from src.judge_comparison import (
    DATASET_PATH,
    SELECTED_QUESTIONS,
    REPEAT_QUESTIONS,
    JUDGES,
    get_result_path
)

from src.batch_evaluate import load_dataset
from src.cache import load_cache


OUTPUT_DIR = Path("results/analysis")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

METRICS = [
    "faithfulness",
    "context_precision",
    "context_recall",
    "answer_relevancy",
    "factual_correctness"
]

DISAGREEMENT_THRESHOLD = 0.30
AGREEMENT_TOLERANCE = 0.10


def load_judge_results():

    items = load_dataset(DATASET_PATH)

    items_by_id = {
        item["id"]: item for item in items
    }

    results = []

    for question_id in SELECTED_QUESTIONS:

        item = items_by_id[question_id]
        cached = load_cache(item["question"])

        if cached is None:
            raise ValueError(
                f"Missing cached response: {question_id}"
            )

        for judge_name, judge_model in JUDGES.items():

            runs = [1]

            if (
                judge_name == "small"
                and question_id in REPEAT_QUESTIONS
            ):
                runs.append(2)

            for run_number in runs:

                path = get_result_path(
                    item=item,
                    raw_response=cached["response"],
                    judge_name=judge_name,
                    judge_model=judge_model,
                    run_number=run_number
                )

                if not path.exists():
                    print(f"Missing result: {path.name}")
                    continue

                with open(path, encoding="utf-8") as file:
                    results.append(json.load(file))

    return results


def create_comparison(results):

    rows = []

    for result in results:

        if result["run_number"] != 1:
            continue

        for metric, score in result["scores"].items():

            rows.append({
                "id": result["id"],
                "question_type": result["question_type"],
                "judge": result["judge_name"],
                "metric": metric,
                "score": score
            })

    df = pd.DataFrame(rows)

    comparison = df.pivot(
        index=["id", "question_type", "metric"],
        columns="judge",
        values="score"
    ).reset_index()

    comparison = comparison.dropna(
        subset=["small", "large"]
    ).copy()

    comparison["difference"] = (
        comparison["large"] - comparison["small"]
    )

    comparison["absolute_difference"] = (
        comparison["difference"].abs()
    )

    comparison["agreement"] = (
        comparison["absolute_difference"]
        <= AGREEMENT_TOLERANCE
    )

    return comparison


def calculate_summary(comparison):

    summary = comparison.groupby("metric").agg(
        small_mean=("small", "mean"),
        large_mean=("large", "mean"),
        mean_difference=("difference", "mean"),
        mean_absolute_difference=(
            "absolute_difference", "mean"
        ),
        max_absolute_difference=(
            "absolute_difference", "max"
        ),
        agreement_rate=("agreement", "mean"),
        count=("id", "count")
    )

    return summary


def calculate_repeat_stability(results):

    rows = []

    for result in results:

        if result["judge_name"] != "small":
            continue

        if result["id"] not in REPEAT_QUESTIONS:
            continue

        for metric, score in result["scores"].items():

            rows.append({
                "id": result["id"],
                "metric": metric,
                "run": result["run_number"],
                "score": score
            })

    df = pd.DataFrame(rows)

    stability = df.pivot(
        index=["id", "metric"],
        columns="run",
        values="score"
    ).reset_index()

    stability = stability.dropna(
        subset=[1, 2]
    ).copy()

    stability = stability.rename(
        columns={1: "run_1", 2: "run_2"}
    )

    stability["absolute_difference"] = (
        stability["run_1"] - stability["run_2"]
    ).abs()

    return stability


def main():

    results = load_judge_results()

    print("Loaded judge evaluations:", len(results))

    comparison = create_comparison(results)

    summary = calculate_summary(comparison)

    disagreements = comparison[
        comparison["absolute_difference"]
        >= DISAGREEMENT_THRESHOLD
    ].sort_values(
        "absolute_difference",
        ascending=False
    )

    stability = calculate_repeat_stability(results)

    print("\nJudge comparison summary:")
    print(summary.round(4).to_string())

    print("\nOverall agreement rate:")
    print(comparison["agreement"].mean())

    print("\nOverall mean absolute difference:")
    print(comparison["absolute_difference"].mean())

    print("\nLarge disagreements:")
    print(disagreements.round(4).to_string(index=False))

    print("\nRepeated-run stability:")
    print(stability.round(6).to_string(index=False))

    comparison.to_csv(
        OUTPUT_DIR / "judge_comparison.csv",
        index=False
    )

    summary.to_csv(
        OUTPUT_DIR / "judge_summary.csv"
    )

    disagreements.to_csv(
        OUTPUT_DIR / "judge_disagreements.csv",
        index=False
    )

    stability.to_csv(
        OUTPUT_DIR / "judge_repeat_stability.csv",
        index=False
    )

    print("\nAnalysis files saved successfully.")


if __name__ == "__main__":
    main()