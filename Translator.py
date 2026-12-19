"""Translate text with an OpenAI-compatible chat-completions API.

Set OPENAI_API_KEY in the environment or in a .env file beside this script, then run:
    python Translator.py --source Spanish --target English "Buenos dias"

Text can also be piped to stdin. Set OPENAI_BASE_URL for a compatible provider.
"""

import argparse
import json
import os
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def load_api_key() -> str | None:
    """Read the API key from the environment or the adjacent .env file."""
    api_key = os.environ.get("OPENAI_API_KEY")
    if api_key:
        return api_key

    dotenv_path = Path(__file__).with_name(".env")
    try:
        lines = dotenv_path.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        return None
    except OSError as error:
        raise RuntimeError(f"Unable to read {dotenv_path.name}: {error.strerror}") from error

    for line_number, line in enumerate(lines, start=1):
        entry = line.strip()
        if not entry or entry.startswith("#"):
            continue
        if entry.startswith("export "):
            entry = entry[len("export ") :].strip()

        name, separator, value = entry.partition("=")
        if name.strip() != "OPENAI_API_KEY":
            continue
        if not separator:
            raise RuntimeError(
                f"Invalid OPENAI_API_KEY entry in {dotenv_path.name} at line {line_number}."
            )

        value = value.strip()
        if value.startswith(("'", '"')):
            if len(value) < 2 or value[-1] != value[0]:
                raise RuntimeError(
                    f"Unclosed quote for OPENAI_API_KEY in {dotenv_path.name} "
                    f"at line {line_number}."
                )
            value = value[1:-1]
        else:
            value = value.split(" #", maxsplit=1)[0].rstrip()
        return value or None

    return None


def translate(
    text: str,
    source_language: str,
    target_language: str,
    api_key: str,
    model: str,
    api_base: str,
    timeout: int = 60,
) -> str:
    """Return a translation from the configured chat-completions endpoint."""
    endpoint = f"{api_base.rstrip('/')}/chat/completions"
    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a professional translator. Translate the user's text "
                    "faithfully into the requested language. Preserve meaning, tone, "
                    "formatting, and names. Return only the translation."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Translate from {source_language} to {target_language}:\n\n{text}"
                ),
            },
        ],
        "temperature": 0,
    }
    request = Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urlopen(request, timeout=timeout) as response:
            result = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"API returned HTTP {error.code}: {details}") from error
    except URLError as error:
        raise RuntimeError(f"Could not connect to translation API: {error.reason}") from error
    except TimeoutError as error:
        raise RuntimeError("Translation API request timed out.") from error
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise RuntimeError("Translation API returned invalid JSON.") from error

    try:
        translation = result["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as error:
        raise RuntimeError("Translation API response did not contain a completion.") from error
    if not isinstance(translation, str) or not translation.strip():
        raise RuntimeError("Translation API returned an empty translation.")
    return translation.strip()


def main() -> int:
    parser = argparse.ArgumentParser(description="Translate text with an LLM.")
    parser.add_argument("--source", default="auto-detected language")
    parser.add_argument("--target", required=True, help="Language to translate into")
    parser.add_argument(
        "--model",
        default=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
        help="Chat-completions model (default: OPENAI_MODEL or gpt-4o-mini)",
    )
    parser.add_argument(
        "--api-base",
        default=os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1"),
        help="API base URL (default: OPENAI_BASE_URL or OpenAI)",
    )
    parser.add_argument("text", nargs="*", help="Text to translate; otherwise read stdin")
    args = parser.parse_args()

    try:
        api_key = load_api_key()
    except RuntimeError as error:
        parser.error(str(error))
    if not api_key:
        parser.error("set OPENAI_API_KEY in the environment or in the adjacent .env file")

    text = " ".join(args.text) if args.text else sys.stdin.read()
    if not text.strip():
        parser.error("provide text as an argument or through stdin")

    try:
        print(
            translate(
                text=text,
                source_language=args.source,
                target_language=args.target,
                api_key=api_key,
                model=args.model,
                api_base=args.api_base,
            )
        )
    except RuntimeError as error:
        print(f"Translation failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())