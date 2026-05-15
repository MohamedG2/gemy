import os
import sys

from anthropic import Anthropic
from dotenv import load_dotenv


def get_client() -> Anthropic:
    load_dotenv()
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        sys.exit("ANTHROPIC_API_KEY is not set. Copy .env.example to .env and fill it in.")
    return Anthropic(api_key=api_key)


def main() -> None:
    client = get_client()
    message = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=256,
        messages=[{"role": "user", "content": "Say hello in one short sentence."}],
    )
    for block in message.content:
        if block.type == "text":
            print(block.text)


if __name__ == "__main__":
    main()
