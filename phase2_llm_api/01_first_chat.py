import json
import os
import time
from pathlib import Path

from dotenv import load_dotenv
from mistralai import Mistral

load_dotenv()


def main() -> None:
    api_key = os.environ.get("MISTRAL_API_KEY")
    if not api_key:
        raise SystemExit("MISTRAL_API_KEY manquante : cree .env a partir de .env.example")
    client = Mistral(api_key=api_key)
    model = "mistral-small-latest"
    messages = [{"role": "user", "content": "Explique en 3 phrases ce qu'est un KV cache."}]
    start = time.perf_counter()
    stream = client.chat.stream(model=model, messages=messages)
    chunks = []
    for event in stream:
        delta = event.data.choices[0].delta.content
        if delta:
            chunks.append(delta)
            print(delta, end="", flush=True)
    elapsed = time.perf_counter() - start
    print()
    record = {
        "model": model,
        "messages": messages,
        "answer": "".join(chunks),
        "elapsed_s": round(elapsed, 2),
    }
    Path("history.json").write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Sauvegarde dans history.json ({elapsed:.2f}s)")


if __name__ == "__main__":
    main()