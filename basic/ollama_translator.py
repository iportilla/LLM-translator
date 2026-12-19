# ollama_translator.py
# The same translator, but it uses a free model running on your own computer.
#
# Before running:
#   1. pip install -r requirements.txt
#   2. Install Ollama from https://ollama.com/download
#   3. Download a model:  ollama pull qwen2.5:7b
#
# No API key is needed.

from openai import OpenAI

# Step 1: Create a client that talks to Ollama instead of OpenAI.
# Ollama does not check the key, but the library needs some value.
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

# Step 2: Ask the user what to translate.
target_language = input("Translate into which language? ")
text = input("Text to translate: ")

# Step 3: Tell the model what we want.
instructions = "You are a translator. Reply with only the translation."
request = f"Translate this text into {target_language}:\n\n{text}"

# Step 4: Send the request to the local model.
response = client.chat.completions.create(
    model="qwen2.5:7b",
    messages=[
        {"role": "system", "content": instructions},
        {"role": "user", "content": request},
    ],
)

# Step 5: Print the model's answer.
translation = response.choices[0].message.content
print(translation)
