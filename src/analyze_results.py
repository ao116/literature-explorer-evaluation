
import json
from pathlib import Path

import pandas as pd

from src.cache import load_cache
from src.batch_evaluate import (
    load_dataset,
    get_result_path
)


DATASET_PATH = Path("data/reviewed_test_set.json")

ANALYSIS_DIR = Path("results/analysis")
ANALYSIS_DIR.mkdir(parents=True, exist_ok=True)

METRIC_COLUMNS = [
    "faithfulness",
    "context_precision",
    "context_recall",
    "answer_relevancy",
    "factual_correctness",
    "abstention_correctness"
]


def load_evaluation_results():

    items = load_dataset(DATASET_PATH)

    results = []
    missing_questions = []

    for item in items:

        cached_response = load_cache(item["question"])

        if cached_response is None:
            missing_questions.append(item["id"])
            continue

        result_path = get_result_path(
            item,
            cached_response["response"]
        )

        if not result_path.exists():
            missing_questions.append(item["id"])
            continue

        with open(result_path, "r", encoding="utf-8") as file:
            result = json.load(file)

        results.append(result)

    print("Expected results:", len(items))
    print("Loaded results:", len(results))
    print("Missing questions:", missing_questions)

    return results


def create_dataframe(results):

    rows = []

    for result in results:

        row = {
            "id": result["id"],
            "question_type": result["question_type"],
            "question": result["question"],
            "latency_seconds": result["latency_seconds"],
            "prompt_tokens": result["usage"].get("prompt_tokens"),
            "completion_tokens": result["usage"].get("completion_tokens"),
            "total_tokens": result["usage"].get("total_tokens"),
            **result["scores"]
        }

        rows.append(row)

    return pd.DataFrame(rows)


def calculate_overall_metrics(df):

    metrics = df[METRIC_COLUMNS]

    return pd.DataFrame({
        "mean": metrics.mean(),
        "std": metrics.std(),
        "count": metrics.count()
    })


def calculate_category_metrics(df):

    return df.groupby("question_type")[METRIC_COLUMNS].agg(
        ["mean", "std", "count"]
    )


def calculate_latency_statistics(df):

    latency = df["latency_seconds"]

    return pd.Series({
        "count": latency.count(),
        "mean": latency.mean(),
        "median": latency.median(),
        "std": latency.std(),
        "p95": latency.quantile(0.95),
        "min": latency.min(),
        "max": latency.max()
    }, name="latency_seconds")


def calculate_category_latency(df):

    return df.groupby("question_type")["latency_seconds"].agg(
        mean="mean",
        median="median",
        std="std",
        p95=lambda x: x.quantile(0.95),
        min="min",
        max="max",
        count="count"
    )


def calculate_token_statistics(df):

    token_columns = [
        "prompt_tokens",
        "completion_tokens",
        "total_tokens"
    ]

    tokens = df[token_columns]

    return pd.DataFrame({
        "mean": tokens.mean(),
        "median": tokens.median(),
        "std": tokens.std(),
        "min": tokens.min(),
        "max": tokens.max(),
        "total": tokens.sum(),
        "count": tokens.count()
    })


def main():

    results = load_evaluation_results()

    df = create_dataframe(results)

    print("\nDataFrame shape:", df.shape)

    print("\nQuestion categories:")
    print(df["question_type"].value_counts())

    print("\nAvailable metric scores:")
    print(df[METRIC_COLUMNS].count())

    # Save individual evaluation results
    df.to_csv(
        ANALYSIS_DIR / "evaluation_results.csv",
        index=False
    )

    # Overall metric statistics
    overall_metrics = calculate_overall_metrics(df)

    print("\nOverall metric scores:")
    print(overall_metrics.round(4))

    overall_metrics.to_csv(
        ANALYSIS_DIR / "overall_metrics.csv"
    )

    # Category-level metric statistics
    category_metrics = calculate_category_metrics(df)

    print("\nCategory-level metric means:")
    print(
        category_metrics.xs(
            "mean",
            axis=1,
            level=1
        ).round(4).to_string()
    )

    print("\nCategory-level metric standard deviations:")
    print(
        category_metrics.xs(
            "std",
            axis=1,
            level=1
        ).round(4).to_string()
    )

    category_metrics.to_csv(
        ANALYSIS_DIR / "category_metrics.csv"
    )

    # Overall latency statistics
    latency_statistics = calculate_latency_statistics(df)

    print("\nLatency statistics (seconds):")
    print(latency_statistics.round(4))

    latency_statistics.to_csv(
        ANALYSIS_DIR / "latency_statistics.csv"
    )

    # Category-level latency statistics
    category_latency = calculate_category_latency(df)

    print("\nLatency by question category:")
    print(category_latency.round(4).to_string())

    category_latency.to_csv(
        ANALYSIS_DIR / "category_latency.csv"
    )

    # Token usage statistics
    token_statistics = calculate_token_statistics(df)

    print("\nToken usage statistics:")
    print(token_statistics.round(2))

    token_statistics.to_csv(
        ANALYSIS_DIR / "token_statistics.csv"
    )

    print("\nAnalysis results saved:", ANALYSIS_DIR)


if __name__ == "__main__":
    main()
