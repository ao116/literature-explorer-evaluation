
import json
from pathlib import Path

import pandas as pd

from src.analyze_results import (
    load_evaluation_results,
    ANALYSIS_DIR
)


def calculate_document_coverage(results):

    rows = []

    for result in results:

        expected_documents = {
            Path(filename).name
            for filename in result["expected_filenames"]
            if filename
        }

        retrieved_documents = {
            Path(context["source"]).name
            for context in result["retrieved_contexts"]
            if context.get("source")
        }

        matched_documents = (
            expected_documents & retrieved_documents
        )

        missing_documents = (
            expected_documents - retrieved_documents
        )

        if expected_documents:

            any_source_hit = int(
                len(matched_documents) > 0
            )

            all_source_hit = int(
                expected_documents.issubset(
                    retrieved_documents
                )
            )

            document_recall = (
                len(matched_documents)
                / len(expected_documents)
            )

        else:

            any_source_hit = None
            all_source_hit = None
            document_recall = None

        row = {
            "id": result["id"],
            "question_type": result["question_type"],
            "question": result["question"],
            "expected_documents": sorted(expected_documents),
            "retrieved_documents": sorted(retrieved_documents),
            "matched_documents": sorted(matched_documents),
            "missing_documents": sorted(missing_documents),
            "expected_document_count": len(expected_documents),
            "retrieved_document_count": len(retrieved_documents),
            "matched_document_count": len(matched_documents),
            "retrieved_chunk_count": len(
                result["retrieved_contexts"]
            ),
            "any_source_hit": any_source_hit,
            "all_source_hit": all_source_hit,
            "document_recall": document_recall
        }

        rows.append(row)

    return pd.DataFrame(rows)


def main():

    results = load_evaluation_results()

    df = calculate_document_coverage(results)

    coverage_metrics = [
        "any_source_hit",
        "all_source_hit",
        "document_recall"
    ]

    # Save individual document coverage results
    df.to_csv(
        ANALYSIS_DIR / "document_coverage.csv",
        index=False
    )

    # Check filename availability
    missing_expected = df[
        df["expected_document_count"] == 0
    ]

    print("\nQuestions without expected filenames:")
    print(missing_expected["id"].tolist())

    # Inspect filename matching
    print("\nFilename matching examples:")

    for question_id in ["Q001", "Q028", "Q041"]:

        selected = df[df["id"] == question_id]

        if selected.empty:
            continue

        row = selected.iloc[0]

        print("\nQuestion:", question_id)
        print("Expected:", row["expected_documents"])
        print("Retrieved:", row["retrieved_documents"])
        print("Matched:", row["matched_documents"])

    # Exclude unanswerable questions from overall
    # answer-evidence coverage statistics
    answerable_df = df[
        df["question_type"] != "unanswerable"
    ]

    overall = pd.DataFrame({
        "mean": answerable_df[coverage_metrics].mean(),
        "std": answerable_df[coverage_metrics].std(),
        "count": answerable_df[coverage_metrics].count()
    })

    print("\nOverall document coverage:")
    print(overall.round(4))

    overall.to_csv(
        ANALYSIS_DIR / "overall_document_coverage.csv"
    )

    # Coverage by question category
    category_coverage = df.groupby(
        "question_type"
    )[coverage_metrics].mean()

    print("\nDocument coverage by category:")
    print(category_coverage.round(4).to_string())

    category_coverage.to_csv(
        ANALYSIS_DIR / "category_document_coverage.csv"
    )

    # Multi-document retrieval failures
    multi_document_failures = df[
        (df["question_type"] == "multi_document")
        & (df["all_source_hit"] == 0)
    ]

    print("\nMulti-document questions with missing papers:")

    for _, row in multi_document_failures.iterrows():

        print("\nQuestion:", row["id"])
        print("Missing:", row["missing_documents"])

    multi_document_failures.to_csv(
        ANALYSIS_DIR / "multi_document_failures.csv",
        index=False
    )

    print("\nDocument coverage analysis completed.")


if __name__ == "__main__":
    main()
