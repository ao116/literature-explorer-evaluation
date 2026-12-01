import time
import requests

from src.config import LITERATURE_API_URL, LITERATURE_API_KEY
from src.cache import load_cache, save_cache


def post_with_retry(url, headers, payload, max_retries=3):
    for attempt in range(max_retries + 1):
        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=120
        )

        if response.status_code in (429, 502):
            if attempt < max_retries:
                wait_time = 2 ** (attempt + 1)

                print(
                    f"HTTP {response.status_code}. "
                    f"Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)
                continue

        response.raise_for_status()
        return response


def ask_question(question, use_cache=True):

    # Check cache
    if use_cache:
        cached_result = load_cache(question)

        if cached_result is not None:
            print("Loaded from cache")
            return cached_result

    # Prepare request
    url = f"{LITERATURE_API_URL}/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {LITERATURE_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ]
    }

    # Send request and measure latency
    start_time = time.perf_counter()

    response = post_with_retry(url, headers, payload)

    latency = time.perf_counter() - start_time

    # Store results
    result = {
        "question": question,
        "latency_seconds": latency,
        "response": response.json()
    }

    # Save to cache
    if use_cache:
        save_cache(question, result)

    return result


if __name__ == "__main__":
    result = ask_question("What is WOLF?")

    response = result["response"]

    answer = response["choices"][0]["message"]["content"]

    contexts = [
        context["text"]
        for context in response["contexts"]
    ]

    print("Question:", result["question"])
    print("Answer:", answer)
    print("Latency:", result["latency_seconds"])
    print("Number of contexts:", len(contexts))
    print("Token usage:", response["usage"])