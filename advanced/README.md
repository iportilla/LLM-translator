# LLM-translator

An LLM-powered command-line translator using an OpenAI-compatible API or a
local Ollama model. The command-line scripts use only the Python standard
library. The optional web interface (`app.py`) needs Streamlit.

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

## Explore the code in a notebook

[`translator.ipynb`](translator.ipynb) imports `Translator.py` and looks inside
it: how the `.env` file is read, the JSON request `translate()` sends, how errors
become clear messages, how the tests use mocks, and how to run the command-line
tools from a notebook. Set `USE_OLLAMA` in the first code cell to choose Ollama
or OpenAI.

Open it from this `advanced` folder (so Python can find the scripts) in VS Code,
or with Jupyter:

```bash
python -m pip install notebook
jupyter notebook translator.ipynb
```

The notebook needs no packages beyond Jupyter itself.

## Web interface

[`app.py`](app.py) is a [Streamlit](https://streamlit.io) page built on the
same `translate()` and `load_api_key()` functions as the command-line tools.
It adds a settings sidebar (backend, model, API base URL, timeout), source and
target language pickers, a history of earlier translations, and a download
button. Errors from `translate()` are shown on the page instead of crashing it.

Install Streamlit (the only package the web interface needs) and run the page
from this folder:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

The OpenAI-compatible backend reads `OPENAI_API_KEY` the same way as
`Translator.py`, and uses `OPENAI_BASE_URL` and `OPENAI_MODEL` as defaults when
they are set.

## Run tests

```bash
python -m unittest -v test_ollama_translator test_app
```

The tests use mocked responses and do not require a running Ollama server.
`test_app.py` drives the Streamlit page with Streamlit's `AppTest`, so it needs
Streamlit installed; `test_ollama_translator.py` needs nothing extra.

## Git commands used

The initial setup created a local repository and connected it to GitHub:

```bash
git init -b main
git remote add origin https://github.com/iportilla/LLM-translator.git
git fetch origin
git add .gitignore README.md Translator.py requirements.txt
git commit -m "Add LLM language translator" -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
```

The remote already had an initial README commit. Its history was merged once
with `git merge --allow-unrelated-histories origin/main --no-edit`; the README
conflict was resolved and committed before `git push -u origin main`. This
special merge is not needed for ordinary updates.

For later updates, the commands used included:

```bash
git fetch origin
git status --short --branch
git diff -- README.md
git diff --check
git check-ignore -v .env .venv
git add README.md
git diff --cached --check
git diff --cached --stat
git commit -m "Document alternative Ollama models" -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
git push origin main
git ls-remote origin refs/heads/main
```

Stage the files relevant to each change; do not commit `.env` or `.venv`.
If the remote has advanced, integrate its changes before pushing.
