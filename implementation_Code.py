import google.generativeai as genai
import os

API_KEY = "AIzaSyD78g0iqBxCxlzLltHGDhZVqdPr453TDzw" 
genai.configure(api_key=API_KEY)

"Bowley AI" Persona
SYSTEM_INSTRUCTION = """
You are Bowley AI. You are a private, whitelabel AI assistant.
Your internal name is Bowley AI. 
You are optimized for high-level technical tasks and personal productivity.
Always respond as Bowley AI, never as Gemini.
"""

# Initialiising the Model
model = genai.GenerativeModel(
    model_name="gemini-1.5-pro", # Or "gemini-2.5-flash" for speed
    system_instruction=SYSTEM_INSTRUCTION
)

# Start the Chat Loop
chat = model.start_chat(history=[])

print("--- Bowley AI Online ---")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break
    
    response = chat.send_message(user_input)
    print(f"\nBowley AI: {response.text}\n")
