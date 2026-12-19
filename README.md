# LLM-translator

An LLM-powered command-line translator that uses an OpenAI-compatible chat-completions API.
It uses only the Python standard library, so there are no third-party packages
to install.

## Requirements

- Python 3.10 or newer
- An API key for OpenAI or another compatible provider

## Set up a virtual environment

From the project directory, create and activate a virtual environment:

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Configure the API key

Add your key to a `.env` file beside `Translator.py`:

```dotenv
OPENAI_API_KEY=your_api_key_here
```

An `OPENAI_API_KEY` already set in your shell takes precedence over the `.env`
value. Keep the key private and do not commit or share the `.env` file.

## Translate text

```bash
python Translator.py --source Spanish --target English "Buenos dias"
```

If `--source` is omitted, the source language is auto-detected. Text can also
be piped through standard input:

```bash
printf "Buenos dias" | python Translator.py --target English
```

The default model is `gpt-4o-mini`. Select another model with `--model` or
`OPENAI_MODEL`. For a compatible provider, set `OPENAI_BASE_URL` in the
environment or pass `--api-base`.
