"""Streamlit web interface for the translator.

Run from this folder with:
    streamlit run app.py

The page reuses translate() and load_api_key() from Translator.py, so the
command-line tools and the web page share the same request and error handling.
"""

import os

import streamlit as st

from Translator import load_api_key, translate

BACKENDS = {
    "Ollama (local)": {
        "api_base": "http://127.0.0.1:11434/v1",
        "model": "qwen2.5:7b",
        "timeout": 300,
    },
    "OpenAI-compatible API": {
        "api_base": os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1"),
        "model": os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
        "timeout": 60,
    },
}
LANGUAGES = ["English", "Spanish", "French", "German", "Portuguese", "Italian",
             "Chinese", "Japanese", "Korean", "Arabic", "Hindi"]
AUTO_DETECT = "Auto-detect"


def resolve_api_key(backend: str) -> str | None:
    """Return the key for the chosen backend, or None if it is missing."""
    if backend.startswith("Ollama"):
        return "ollama"
    try:
        return load_api_key()
    except RuntimeError as error:
        st.sidebar.error(str(error))
        return None


st.set_page_config(page_title="LLM Translator", page_icon="🌐")
st.title("🌐 LLM Translator")

# --- Settings in the sidebar -------------------------------------------------
with st.sidebar:
    st.header("Settings")
    backend = st.selectbox("Backend", list(BACKENDS))
    defaults = BACKENDS[backend]
    model = st.text_input("Model", defaults["model"])
    api_base = st.text_input("API base URL", defaults["api_base"])
    timeout = st.number_input("Timeout (seconds)", 5, 600, defaults["timeout"], step=5)

api_key = resolve_api_key(backend)
if api_key is None:
    st.warning("Set OPENAI_API_KEY in the environment or in a .env file beside Translator.py.")

# --- Main form ---------------------------------------------------------------
col_source, col_target = st.columns(2)
source = col_source.selectbox("From", [AUTO_DETECT, *LANGUAGES])
target = col_target.selectbox("To", LANGUAGES, index=LANGUAGES.index("Spanish"))

with st.form("translate"):
    text = st.text_area("Text", height=150, placeholder="Type or paste text to translate")
    submitted = st.form_submit_button("Translate", type="primary", disabled=api_key is None)

if "history" not in st.session_state:
    st.session_state.history = []

if submitted:
    if not text.strip():
        st.error("Enter some text to translate.")
    else:
        with st.spinner(f"Translating with {model}..."):
            try:
                result = translate(
                    text=text,
                    source_language="auto-detected language" if source == AUTO_DETECT else source,
                    target_language=target,
                    api_key=api_key,
                    model=model,
                    api_base=api_base,
                    timeout=int(timeout),
                )
            except RuntimeError as error:
                st.error(f"Translation failed: {error}")
            else:
                st.session_state.history.insert(0, (source, target, text, result))

# --- Results -----------------------------------------------------------------
if st.session_state.history:
    _, latest_target, _, latest = st.session_state.history[0]
    st.subheader(f"Translation ({latest_target})")
    st.code(latest, language=None, wrap_lines=True)
    st.download_button("Download translation", latest, file_name="translation.txt")

    if len(st.session_state.history) > 1:
        with st.expander("Earlier translations"):
            for src, tgt, original, translated in st.session_state.history[1:]:
                st.markdown(f"**{src} → {tgt}**")
                st.text(original)
                st.text(translated)
                st.divider()
