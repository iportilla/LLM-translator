# LLM Translator

Programs that translate text with a large language model (LLM),
either OpenAI's online models or a free model running on your own computer with
[Ollama](https://ollama.com/download).

The same translator is provided at two levels. Start with `basic`, then compare
it with `advanced` to see how a short script grows into a robust tool.

| Folder | Who it's for | What you'll see |
| --- | --- | --- |
| [`basic/`](basic/) | Students new to Python | About 35 lines per script. Asks two questions with `input()`, calls the model through the `openai` package, prints the answer. A 45-line Streamlit web page does the same. |
| [`advanced/`](advanced/) | Students comfortable with functions and modules | Command-line options with `argparse`, raw HTTP calls with only the standard library, error handling, and unit tests. Its Streamlit web page adds settings, history, and tests. |

## Quick start

Python 3.10 or newer is required for both versions.

```bash
cd basic
python3 -m venv .venv
source .venv/bin/activate        # Windows: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python ollama_translator.py      # or: python translator.py (needs an OpenAI key)
```

### Prefer a web page?

Each folder has a Streamlit app, `app.py`. After installing the requirements,
run it from inside the folder:

```bash
streamlit run app.py
```

| App | What it shows |
| --- | --- |
| [basic/app.py](basic/app.py) | A title, a model choice, two text boxes, and a Translate button. |
| [advanced/app.py](advanced/app.py) | Reuses `Translator.py`; adds a settings sidebar, language pickers, error messages, history, and a download button. |

### Prefer notebooks?

Each folder also has a Jupyter notebook, `translator.ipynb`, that runs the
translator step by step with explanations and exercises. Open it in VS Code, or
run `pip install notebook` and then `jupyter notebook` from inside the folder.

| Notebook | What it covers |
| --- | --- |
| [basic/translator.ipynb](basic/translator.ipynb) | Builds the translator one cell at a time, then wraps it in a function. |
| [advanced/translator.ipynb](advanced/translator.ipynb) | Looks inside `Translator.py`: the raw HTTP request, error handling, mocked tests, and the command-line options. |

Each folder has its own README with full setup steps:

- [basic/README.md](basic/README.md): setup, the notebook, the web app, a step-by-step walk
  through the code, how it is simpler than the advanced version, and exercises.
- [advanced/README.md](advanced/README.md): command-line options, choosing
  Ollama models, the notebook, the web interface, running the tests, and the
  Git workflow used.

## Two ways to run a model

| | OpenAI | Ollama |
| --- | --- | --- |
| Runs | In the cloud | On your computer |
| Cost | Pay per use | Free |
| Needs | An API key in a `.env` file | Ollama installed and a model downloaded (`ollama pull qwen2.5:7b`) |
| Script | `translator.py` / `Translator.py` | `ollama_translator.py` / `OllamaTranslator.py` |
| Notebook | Set `USE_OLLAMA = False` | Set `USE_OLLAMA = True` (the default) |

Ollama understands the same API format as OpenAI, so in both folders the two
scripts differ mainly in where they send the request.

## Keep your key private

Never commit your `.env` file. The `.gitignore` in this repository already
excludes `.env` and `.venv/`.
