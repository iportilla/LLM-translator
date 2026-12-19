# Basic LLM Translator

Two short Python programs that translate text with a large language model (LLM):

| File | Uses | Needs |
| --- | --- | --- |
| `translator.py` | OpenAI's online models | An OpenAI API key |
| `ollama_translator.py` | A free model on your own computer | [Ollama](https://ollama.com/download) |
| `translator.ipynb` | Either one, step by step in Jupyter | Jupyter, or VS Code |
| `app.py` | Either one, as a web page | Streamlit (installed by `requirements.txt`) |

Both programs ask you two questions, send them to the model, and print the answer:

```
Translate into which language? Spanish
Text to translate: Good morning, class!
¡Buenos días, clase!
```

## 1. Set up Python

You need Python 3.10 or newer (the `openai` package requires it). Open a terminal in this `basic` folder and run:

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Windows (PowerShell)**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

This installs three packages:

- `openai`: talks to the model for us.
- `python-dotenv`: reads your API key from a `.env` file.
- `streamlit`: turns a Python script into a web page (used by `app.py`).

## 2a. Run the OpenAI version

Create a file named `.env` in this folder with one line:

```
OPENAI_API_KEY=your_api_key_here
```

Keep this file private. Never share it or upload it to GitHub (the included
`.gitignore` keeps Git from uploading it).

Then run:

```bash
python translator.py
```

## 2b. Run the Ollama version (free, no key)

1. Install Ollama from https://ollama.com/download and open it.
2. Download a model (about 4.7 GB, only once):

   ```bash
   ollama pull qwen2.5:7b
   ```

3. Run:

   ```bash
   python ollama_translator.py
   ```

The first translation can be slow while the model loads.

## 2c. Or use the notebook

[`translator.ipynb`](translator.ipynb) walks through the same program one step
per cell, with an explanation above each step. It works with Ollama or OpenAI:
set `USE_OLLAMA` in the second code cell.

Open it in VS Code (with the Python and Jupyter extensions), or start Jupyter
from this folder:

```bash
pip install notebook
jupyter notebook translator.ipynb
```

Run the cells in order with **Shift + Enter**. The notebook ends by wrapping the
steps in a `translate()` function, then gives exercises to try.

## 2d. Or use the web app

[`app.py`](app.py) is the same translator as a web page, built with
[Streamlit](https://streamlit.io). Run it from this folder:

```bash
streamlit run app.py
```

Your browser opens the page (if not, go to http://localhost:8501). Pick Ollama
or OpenAI, type the target language and your text, and click **Translate**.
Press **Ctrl + C** in the terminal to stop it.

With Streamlit, each widget is one line of Python:

| Code | What appears on the page |
| --- | --- |
| `st.title("LLM Translator")` | A big heading |
| `st.radio("Model", [...])` | Round buttons to pick one option |
| `st.text_input(...)` / `st.text_area(...)` | A one-line box / a bigger box for typing |
| `st.button("Translate")` | A button; it is `True` on the run where it was clicked |
| `st.success(translation)` | A green box with the answer |

Streamlit runs the whole script again from the top every time you click or
type, so the code reads just like the other two programs.

## How the code works

Both programs follow the same steps, marked with comments in the code:

1. **Create a client.** The client is the object that sends our requests to the model.
2. **Ask the user** for the target language and the text, using `input()`.
3. **Write the messages.** A *system* message tells the model its job; a *user*
   message holds the actual request.
4. **Send the request** with `client.chat.completions.create(...)`.
5. **Print the answer**, found at `response.choices[0].message.content`.

Compare the two files side by side: the only real difference is the line that
creates the client. Ollama understands the same format as OpenAI, so the rest of
the code is identical.

## How these are simpler than the original scripts

The original `Translator.py` and `OllamaTranslator.py` (in the `advanced` folder) are
well-built tools, but they use many ideas a beginner hasn't learned yet. These
versions keep only the core idea.

| | Original scripts | Basic scripts |
| --- | --- | --- |
| Length | ~170 + ~45 lines | ~35 lines each |
| Getting input | Command-line flags with `argparse`, or text piped through stdin | Two `input()` questions |
| Calling the model | Builds the HTTP request by hand with `urllib`, `json`, and headers | One call through the `openai` package |
| Reading the API key | A 40-line function that parses `.env` by hand | `load_dotenv()` (one line) |
| Error handling | `try`/`except` for five kinds of errors, custom messages, exit codes | None: if something goes wrong, Python shows the error |
| Code structure | Functions, type hints (`str \| None`), `main()`, `if __name__ == "__main__"` | Runs top to bottom, one step after another |
| Sharing code | The Ollama script imports `translate()` from `Translator.py` | Each file stands alone |
| Options | Choose source language, model, API address, timeout | Fixed model; only the target language is asked |

What we gave up to get there:

- **No third-party packages** was a goal of the originals; the basic version
  installs `openai` and `python-dotenv` because they hide the hard parts.
- **Friendly error messages.** A missing key or a stopped Ollama server shows a
  Python traceback instead of a one-line message. Reading the last line of the
  traceback usually explains the problem.
- **Automation.** The originals can be used in scripts and pipelines
  (`printf "Hola" | python Translator.py --target English`); the basic versions
  are meant to be run by a person typing.

## Try it yourself

1. Change the model: in `translator.py`, try `"gpt-4o"`; in
   `ollama_translator.py`, run `ollama pull gemma3:4b` and use `"gemma3:4b"`.
2. Change the `instructions` so the model translates into very formal language,
   or explains one tricky word after the translation.
3. Put steps 2 to 5 inside a `while True:` loop so you can translate many
   sentences without restarting. Stop when the user types `quit`.
4. Add a `try`/`except` around the request that prints a friendly message when
   Ollama isn't running. Compare your version with the original
   `advanced/OllamaTranslator.py`.
5. In `app.py`, replace the target-language text box with
   `st.selectbox("Translate into", ["Spanish", "French", "German"])`. Then add
   a second selectbox for the source language and use it in `request`.
