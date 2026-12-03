import asyncio
import json
from pathlib import Path

from src.evaluate import create_metrics
from src.config import (
    LEHMUS_SMALL_MODEL,
    LEHMUS_LARGE_MODEL
)
from src.analyze_results import load_evaluation_results


OUTPUT_DIR = Path("results/judge_diagnostics")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


async def inspect_direction(metric, text, reference):

    claims = await metric._decompose_claims(text)

    print("\nExtracted claims:")

    for index, claim in enumerate(claims, start=1):
        print(f"{index}. {claim}")

    print(f"Number of claims: {len(claims)}")

    if not claims:
        print("WARNING: No claims extracted")

        return {
            "claims": [],
            "verification": None,
            "verdicts": []
        }

    verification = await metric._verify_claims(
        claims,
        reference
    )

    verification_data = verification.model_dump(
        mode="json"
    )

    print("\nFull verification output:")

    print(json.dumps(
        verification_data,
        indent=2,
        ensure_ascii=False
    ))

    verdicts = [
        bool(statement.verdict)
        for statement in verification.statements
    ]

    print("\nVerdicts:", verdicts)

    if len(claims) != len(verdicts):
        print(
            "WARNING: Number of claims and "
            "verdicts do not match"
        )

    return {
        "claims": claims,
        "verification": verification_data,
        "verdicts": verdicts
    }


async def debug_factual_correctness(
    result,
    judge_name,
    judge_model
):

    output_path = OUTPUT_DIR / (
        f"{result['id']}_{judge_name}_factual_debug.json"
    )

    if output_path.exists():
        print(f"Diagnostic already completed: {output_path}")
        return

    metric = create_metrics(
        judge_model
    )["factual_correctness"]

    answer = result["generated_answer"]
    reference = result["reference_answer"]

    print("\n" + "=" * 70)
    print("Judge:", judge_name)
    print("Question:", result["id"])
    print("=" * 70)

    print("\nGenerated answer:")
    print(answer)

    print("\nReference answer:")
    print(reference)

    print("\n--- Generated answer -> Reference ---")

    forward = await inspect_direction(
        metric,
        answer,
        reference
    )

    print("\n--- Reference -> Generated answer ---")

    backward = await inspect_direction(
        metric,
        reference,
        answer
    )

    tp = sum(forward["verdicts"])

    fp = sum(
        not verdict
        for verdict in forward["verdicts"]
    )

    fn = sum(
        not verdict
        for verdict in backward["verdicts"]
    )

    denominator = 2 * tp + fp + fn

    f1 = (
        2 * tp / denominator
        if denominator > 0
        else 0.0
    )

    print("\n--- Score calculation ---")
    print("TP:", tp)
    print("FP:", fp)
    print("FN:", fn)
    print("F1:", round(f1, 2))

    diagnostic = {
        "id": result["id"],
        "judge_name": judge_name,
        "judge_model": judge_model,
        "question": result["question"],
        "generated_answer": answer,
        "reference_answer": reference,
        "atomicity": metric.atomicity,
        "coverage": metric.coverage,
        "forward": forward,
        "backward": backward,
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "factual_correctness": round(f1, 2)
    }

    output_path.write_text(
        json.dumps(
            diagnostic,
            indent=2,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    print(f"\nDiagnostic saved: {output_path}")


async def main():

    results = load_evaluation_results()

    result = next(
        item for item in results
        if item["id"] == "Q001"
    )

    judges = {
        "small": LEHMUS_SMALL_MODEL,
        "large": LEHMUS_LARGE_MODEL
    }

    for judge_name, judge_model in judges.items():

        await debug_factual_correctness(
            result,
            judge_name,
            judge_model
        )


if __name__ == "__main__":
    asyncio.run(main())