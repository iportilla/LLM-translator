# translator.py
# A simple language translator that uses OpenAI.
#
# Before running:
#   1. pip install -r requirements.txt
#   2. Create a file named .env in this folder containing:
#        OPENAI_API_KEY=your_api_key_here

from dotenv import load_dotenv
from openai import OpenAI

# Step 1: Load the API key from the .env file.
load_dotenv()

# Step 2: Create a client. It finds OPENAI_API_KEY automatically.
client = OpenAI()

# Step 3: Ask the user what to translate.
target_language = input("Translate into which language? ")
text = input("Text to translate: ")

# Step 4: Tell the model what we want.
instructions = "You are a translator. Reply with only the translation."
request = f"Translate this text into {target_language}:\n\n{text}"

# Step 5: Send the request to the model.
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": instructions},
        {"role": "user", "content": request},
    ],
)

# Step 6: Print the model's answer.
translation = response.choices[0].message.content
print(translation)
