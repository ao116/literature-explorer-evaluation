
from pathlib import Path

import pandas as pd

from src.analyze_results import (
    load_evaluation_results,
    ANALYSIS_DIR,
    METRIC_COLUMNS
)


def get_retrieved_documents(result):

    return {
        Path(context["source"]).name
        for context in result["retrieved_contexts"]
        if context.get("source")
    }


def jaccard_similarity(set_a, set_b):

    union = set_a | set_b

    if not union:
        return None

    intersection = set_a & set_b

    return len(intersection) / len(union)


def calculate_paraphrase_analysis(results):

    results_by_id = {
        result["id"]: result
        for result in results
    }

    rows = []

    for paraphrased in results:

        if paraphrased["question_type"] != "paraphrased":
            continue

        original_id = paraphrased.get("paraphrase_of")

        if original_id not in results_by_id:
            raise ValueError(
                f"Missing original question: {original_id}"
            )

        original = results_by_id[original_id]

        original_documents = get_retrieved_documents(
            original
        )

        paraphrased_documents = get_retrieved_documents(
            paraphrased
        )

        row = {
            "original_id": original_id,
            "paraphrased_id": paraphrased["id"],
            "original_question": original["question"],
            "paraphrased_question": paraphrased["question"],
            "original_documents": sorted(
                original_documents
            ),
            "paraphrased_documents": sorted(
                paraphrased_documents
            ),
            "document_jaccard": jaccard_similarity(
                original_documents,
                paraphrased_documents
            )
        }

        for metric in METRIC_COLUMNS:

            original_score = original["scores"].get(metric)

            paraphrased_score = paraphrased["scores"].get(
                metric
            )

            if (
                original_score is None
                or paraphrased_score is None
            ):
                continue

            difference = (
                paraphrased_score - original_score
            )

            row[f"{metric}_original"] = original_score

            row[f"{metric}_paraphrased"] = (
                paraphrased_score
            )

            row[f"{metric}_difference"] = difference

            row[f"{metric}_absolute_difference"] = abs(
                difference
            )

        rows.append(row)

    return pd.DataFrame(rows)


def calculate_summary(df):

    rows = []

    for metric in METRIC_COLUMNS:

        difference_column = f"{metric}_difference"

        if difference_column not in df.columns:
            continue

        row = {
            "metric": metric,
            "original_mean": df[
                f"{metric}_original"
            ].mean(),
            "paraphrased_mean": df[
                f"{metric}_paraphrased"
            ].mean(),
            "mean_difference": df[
                difference_column
            ].mean(),
            "mean_absolute_difference": df[
                f"{metric}_absolute_difference"
            ].mean(),
            "max_absolute_difference": df[
                f"{metric}_absolute_difference"
            ].max(),
            "count": df[difference_column].count()
        }

        rows.append(row)

    return pd.DataFrame(rows).set_index("metric")


def main():

    results = load_evaluation_results()

    df = calculate_paraphrase_analysis(results)

    print("\nNumber of paraphrase pairs:", len(df))

    df.to_csv(
        ANALYSIS_DIR / "paraphrase_pairs.csv",
        index=False
    )

    difference_columns = [
        f"{metric}_difference"
        for metric in METRIC_COLUMNS
        if f"{metric}_difference" in df.columns
    ]

    print("\nIndividual paraphrase differences:")

    print(
        df[
            [
                "original_id",
                "paraphrased_id",
                "document_jaccard",
                *difference_columns
            ]
        ].round(4).to_string(index=False)
    )

    summary = calculate_summary(df)

    print("\nParaphrase robustness summary:")
    print(summary.round(4).to_string())

    summary.to_csv(
        ANALYSIS_DIR / "paraphrase_summary.csv"
    )

    print(
        "\nMean document Jaccard similarity:",
        round(df["document_jaccard"].mean(), 4)
    )

    print("\nParaphrase analysis completed.")


if __name__ == "__main__":
    main()
