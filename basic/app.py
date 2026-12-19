# app.py
# A web page for the translator, made with Streamlit.
#
# Run it with:
#   streamlit run app.py
# Your browser opens the page automatically.

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

# Step 1: Show a title at the top of the page.
st.title("LLM Translator")

# Step 2: Let the user pick where the model runs.
choice = st.radio("Model", ["Ollama (on this computer)", "OpenAI (online)"])

if choice == "Ollama (on this computer)":
    client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
    model = "qwen2.5:7b"
else:
    load_dotenv()          # reads OPENAI_API_KEY from the .env file
    client = OpenAI()
    model = "gpt-4o-mini"

# Step 3: Boxes for the user to type in.
target_language = st.text_input("Translate into", "Spanish")
text = st.text_area("Text to translate", "Good morning, class!")

# Step 4: When the button is clicked, ask the model and show the answer.
if st.button("Translate"):
    instructions = "You are a translator. Reply with only the translation."
    request = f"Translate this text into {target_language}:\n\n{text}"

    with st.spinner("Translating..."):
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": instructions},
                {"role": "user", "content": request},
            ],
        )

    translation = response.choices[0].message.content
    st.success(translation)
