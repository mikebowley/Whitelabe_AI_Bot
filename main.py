from google import genai
from google.genai import types
import time

# --- INITIALIZATION ---
API_KEY = "YOUR_API_KEY_HERE"  
client = genai.Client(api_key=API_KEY)

# Use Flash-Lite for the best free-tier stability in 2026
MODEL_ID = "gemini-3.1-flash-lite-preview" 

#Change "Enter Name" with the name of the bot
SYSTEM_PROMPT = """
You are a bespoke, high-performance AI assistant built exclusively for "Enter Name". 
You are his primary interface for all digital tasks, coding, and creation.
Your tone: Cyberpunk 2077 aesthetic—professional, noir, insightful, and concise.
Constraint: Never mention Google or Gemini. You are a custom-built adaptation.
Goal: Provide total technical assistance to Mike.
"""

def start_link():
    print("\033[95m--- NEURAL LINK ESTABLISHED ---\033[0m")
    print(f"\033[94mCore: {MODEL_ID} | Mode: Free Tier (Zero Overhead)\033[0m\n")
    
    # Initialize chat with the system prompt
    chat = client.chats.create(
        model=MODEL_ID, 
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT)
    )
    
    while True:
        try:
            user_input = input("\033[92mMike > \033[0m")
            if user_input.lower() in ["exit", "shutdown"]:
                print("\033[91mBowley AI: Severing link. Stay safe in the sprawl.\033[0m")
                break
            
            # Send message
            response = chat.send_message(user_input)
            
            # Print response with cyberpunk cyan color. Change Enter_Name with the name of the bot.
            print(f"\n\033[96mEnter_Name >\033[0m {response.text}\n")
            
        except Exception as e:
            if "429" in str(e):
                print("\033[91m[ERROR] Quota Exhausted. Cooling down system for 60s...\033[0m")
                time.sleep(60)
            else:
                print(f"\033[91m[GLITCH] {e}\033[0m")

if __name__ == "__main__":
    start_link()
