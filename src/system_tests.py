import json
import time
from pathlib import Path

import requests

from src.config import (
    LITERATURE_API_URL,
    LITERATURE_API_KEY
)


RESULTS_DIR = Path("results/system_tests")
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "Authorization": f"Bearer {LITERATURE_API_KEY}",
    "Content-Type": "application/json"
}


def send_request(route, payload):
    url = f"{LITERATURE_API_URL}{route}"

    start_time = time.perf_counter()

    try:
        response = requests.post(
            url,
            headers=HEADERS,
            json=payload,
            timeout=120
        )

        latency = time.perf_counter() - start_time

        try:
            body = response.json()
        except ValueError:
            body = response.text

        return {
            "status_code": response.status_code,
            "latency_seconds": latency,
            "response": body
        }

    except requests.RequestException as error:
        return {
            "status_code": None,
            "latency_seconds": (
                time.perf_counter() - start_time
            ),
            "error": type(error).__name__
        }


def test_error_handling():
    test_cases = [
        {
            "name": "valid_request",
            "payload": {
                "messages": [
                    {
                        "role": "user",
                        "content": "What is WOLF?"
                    }
                ]
            }
        },
        {
            "name": "empty_question",
            "payload": {
                "messages": [
                    {"role": "user", "content": ""}
                ]
            }
        },
        {
            "name": "whitespace_question",
            "payload": {
                "messages": [
                    {"role": "user", "content": "   "}
                ]
            }
        },
        {
            "name": "missing_messages",
            "payload": {}
        },
        {
            "name": "empty_messages",
            "payload": {"messages": []}
        },
        {
            "name": "invalid_message_format",
            "payload": {"messages": "invalid"}
        }
    ]

    results = []

    for test in test_cases:
        print(f"\nTesting: {test['name']}")

        result = send_request(
            "/v1/chat/completions",
            test["payload"]
        )

        results.append({
            "test_name": test["name"],
            "payload": test["payload"],
            **result
        })

        print("Status code:", result["status_code"])
        print(
            "Latency:",
            round(result["latency_seconds"], 3)
        )

        time.sleep(1)

    output_path = RESULTS_DIR / "error_handling.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(
            results,
            file,
            indent=2,
            ensure_ascii=False
        )

    print("\nResults saved:", output_path)


def test_error_reproducibility():
    test_cases = {
        "whitespace_question": {
            "messages": [
                {"role": "user", "content": "   "}
            ]
        },
        "invalid_message_format": {
            "messages": "invalid"
        }
    }

    results = []

    for name, payload in test_cases.items():
        for attempt in range(3):
            result = send_request(
                "/v1/chat/completions",
                payload
            )

            results.append({
                "test_name": name,
                "attempt": attempt + 1,
                "payload": payload,
                **result
            })

            print(
                name,
                "Attempt:", attempt + 1,
                "Status:", result["status_code"]
            )

            time.sleep(2)

    output_path = RESULTS_DIR / "error_reproducibility.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(
            results,
            file,
            indent=2,
            ensure_ascii=False
        )

    print("\nResults saved:", output_path)


if __name__ == "__main__":
    test_error_handling()