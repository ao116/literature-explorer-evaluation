
import argparse
from pathlib import Path

from src.analyze_results import (
    load_evaluation_results,
    ANALYSIS_DIR
)


INSPECTION_DIR = ANALYSIS_DIR / "inspections"

INSPECTION_DIR.mkdir(
    parents=True,
    exist_ok=True
)


def inspect_result(result):

    lines = []

    def add(text=""):
        lines.append(str(text))

    add("=" * 80)
    add(f"Question ID: {result['id']}")
    add(f"Category: {result['question_type']}")
    add("=" * 80)

    add("\nQUESTION:")
    add(result["question"])

    add("\nREFERENCE ANSWER:")
    add(result["reference_answer"])

    add("\nGENERATED ANSWER:")
    add(result["generated_answer"])

    add("\nMETRIC SCORES:")

    for metric, score in result["scores"].items():
        add(f"{metric}: {score:.4f}")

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

    missing_documents = (
        expected_documents - retrieved_documents
    )

    add("\nEXPECTED DOCUMENTS:")

    for document in sorted(expected_documents):
        add(f"- {document}")

    add("\nRETRIEVED DOCUMENTS:")

    for document in sorted(retrieved_documents):
        add(f"- {document}")

    add("\nMISSING DOCUMENTS:")

    if missing_documents:
        for document in sorted(missing_documents):
            add(f"- {document}")
    else:
        add("None")

    add("\nRETRIEVED CONTEXTS:")

    for rank, context in enumerate(
        result["retrieved_contexts"],
        start=1
    ):

        source = context.get("source", "Unknown")

        is_expected = (
            Path(source).name in expected_documents
        )

        add("\n" + "-" * 80)

        add(f"Retrieval rank: {rank}")
        add(f"Source: {source}")
        add(f"Expected document: {is_expected}")
        add(f"Page: {context.get('page', 'Unknown')}")
        add(f"Retrieval score: {context.get('score')}")

        add("\nPassage:")
        add(context.get("text", ""))

    add("\n" + "=" * 80)

    output = "\n".join(lines)

    return output


def main(question_ids):

    results = load_evaluation_results()

    results_by_id = {
        result["id"]: result
        for result in results
    }

    for question_id in question_ids:

        question_id = question_id.upper()

        if question_id not in results_by_id:
            print(f"Question not found: {question_id}")
            continue

        result = results_by_id[question_id]

        output = inspect_result(result)

        print(output)

        output_path = (
            INSPECTION_DIR / f"{question_id}.txt"
        )

        output_path.write_text(
            output,
            encoding="utf-8"
        )

        print(f"\nInspection saved: {output_path}")


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "question_ids",
        nargs="+",
        help="Question IDs to inspect"
    )

    args = parser.parse_args()

    main(args.question_ids)
