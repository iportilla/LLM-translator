# LLM-translator

An LLM-powered command-line translator using an OpenAI-compatible API or a
local Ollama model. It uses only the Python standard library, so there are no
third-party packages to install.

## Requirements

- Python 3.10 or newer
- For `Translator.py`: an API key for OpenAI or another compatible provider
- For `OllamaTranslator.py`: Ollama and a locally installed model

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

## OpenAI-compatible translator

### Configure the API key

Add your key to a `.env` file beside `Translator.py`:

```dotenv
OPENAI_API_KEY=your_api_key_here
```

An `OPENAI_API_KEY` already set in your shell takes precedence over the `.env`
value. Keep the key private and do not commit or share the `.env` file.

### Translate text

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

## Local translation with Ollama

1. [Install Ollama](https://ollama.com/download) and ensure its local server is
   running. If needed, start it with `ollama serve` in a separate terminal.
2. Download the default model:

   ```bash
   ollama pull qwen2.5:7b
   ```

3. Run the local translator:

   ```bash
   python OllamaTranslator.py --source Spanish --target English "Buenos dias"
   ```

No API key is needed. The script connects to Ollama at `127.0.0.1:11434`.
As with the API translator, `--source` is optional and text can be piped
through standard input. Use `--model` to select another installed model:

```bash
printf "Hello" | python OllamaTranslator.py --target Spanish --model qwen2.5:7b
```

For local-only inference, choose a locally downloaded model rather than an
Ollama cloud model. The first request may take time while the model loads.

### Other models to try

| Model | Download size | Notes |
| --- | --- | --- |
| [Gemma 3 4B](https://ollama.com/library/gemma3) (`gemma3:4b`) | ~3.4 GB | Compact multilingual option. |
| [Qwen3 8B](https://ollama.com/library/qwen3) (`qwen3:8b`) | ~5.2 GB | Multilingual general-purpose model. |
| [Aya Expanse 8B](https://ollama.com/library/aya-expanse) (`aya-expanse:8b`) | ~5.1 GB | Trained for 23 languages; check its non-commercial license. |

For example:

```bash
ollama pull gemma3:4b
python OllamaTranslator.py --model gemma3:4b --target Spanish "Hello"
```

Download sizes are not total memory requirements. Translation quality varies
by model and language; compare results for your own text.
[TranslateGemma](https://ollama.com/library/translategemma) is designed for
translation, but its recommended prompt format differs from this script's
general-purpose prompt and may require an adjustment for best results.

## Run tests

```bash
python -m unittest -v test_ollama_translator
```

The tests use mocked responses and do not require a running Ollama server.
