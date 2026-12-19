"""Translate text using a locally running Ollama model."""

import argparse
import sys

from Translator import translate


def main() -> int:
    parser = argparse.ArgumentParser(description="Translate text with local Ollama.")
    parser.add_argument("--source", default="auto-detected language")
    parser.add_argument("--target", required=True, help="Language to translate into")
    parser.add_argument(
        "--model",
        default="qwen2.5:7b",
        help="Installed Ollama model (default: qwen2.5:7b)",
    )
    parser.add_argument("text", nargs="*", help="Text to translate; otherwise read stdin")
    args = parser.parse_args()

    text = " ".join(args.text) if args.text else sys.stdin.read()
    if not text.strip():
        parser.error("provide text as an argument or through stdin")

    try:
        print(
            translate(
                text=text,
                source_language=args.source,
                target_language=args.target,
                api_key="ollama",
                model=args.model,
                api_base="http://127.0.0.1:11434/v1",
                timeout=300,
            )
        )
    except RuntimeError as error:
        print(f"Translation failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
