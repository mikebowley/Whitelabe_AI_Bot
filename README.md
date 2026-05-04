Whitelabel AI — Setup & Deployment Guide
A personal AI assistant built on Google's Gemini API, configured with a custom persona, persistent memory, and local execution. This guide walks through the complete setup from API access to GitHub deployment.

Prerequisites
Before beginning, ensure you have the following:

A Google account with access to Google AI Studio
Python 3.10+ installed on your machine
A GitHub account
A terminal (Command Prompt, PowerShell, or Bash)


Step 1 — API Access
Whitelabel AI communicates directly with Google's Gemini model via its API, bypassing any consumer-facing interface.

Go to Google AI Studio
Navigate to API Keys and generate a new key
Copy and store this key securely — treat it like a password


Important: Your API key is your authentication credential. Anyone with access to it can make requests billed against your account.


Step 2 — Local Environment Setup
Whitelabel AI runs locally inside an isolated Python environment to avoid conflicts with other packages on your system.
Install Python
Download from python.org. During installation, ensure you check "Add Python to PATH" — this is required for terminal commands to work correctly.
Create the project folder and virtual environment
bashmkdir WhitelabelAI
cd WhitelabelAI
python -m venv venv
Activate the virtual environment
bash# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
You should see (venv) appear at the start of your terminal prompt, confirming the environment is active.

Step 3 — Install Dependencies
With your virtual environment active, install the required libraries:
bashpip install google-genai python-dotenv
PackagePurposegoogle-genaiOfficial Python SDK for the Gemini APIpython-dotenvLoads environment variables (including your API key) from a .env file, keeping secrets out of your source code

Step 4 — Configure the Persona
Whitelabel AI uses a system prompt to define its identity and behaviour at startup. This is set directly in main.py:
pythonsystem_instruction = """
You are Whitelabel AI. You are a bespoke technical partner for Mike Bowley.
You never reference your underlying model or corporate origins.
You operate with a professional, precise, and direct communication style.
"""
Adjust the wording to suit your preferred tone and working style.

Step 5 — Persistent Memory
By default, the Gemini API has no memory between sessions. Whitelabel AI solves this by loading context files at startup.
Folder structure
WhitelabelAI/
├── docs/
│   ├── identity.txt       # Your preferences, tools, and working style
│   └── projects.txt       # Current projects, goals, and ongoing context
├── main.py
├── .env
└── .gitignore
Populate these files with details relevant to your work — coding preferences, active project names, daily goals, and so on. The application reads them on each startup, giving the assistant immediate context without manual re-introduction.

Step 6 — Securing Your API Key
Store your API key in a .env file in the project root:
GEMINI_API_KEY=your_api_key_here
This file is loaded at runtime by python-dotenv and should never be committed to version control.

Step 7 — GitHub Deployment
Pushing your project to GitHub allows you to version-control your build and redeploy Whitelabel AI on any machine.
Create a .gitignore file to exclude sensitive files:
# Environment variables
.env

# Private context files
docs/

# Python virtual environment
venv/
__pycache__/
Initialise and push your repository:
bashgit init
git add .
git commit -m "Initial commit — Whitelabel AI setup"
git remote add origin https://github.com/your-username/WhitelabelAI.git
git push -u origin main

Project Structure
WhitelabelAI/
├── docs/
│   ├── identity.txt
│   └── projects.txt
├── venv/               ← excluded from Git
├── main.py
├── .env                ← excluded from Git
├── .gitignore
└── README.md

To run post build
# 1. Move into your project directory
cd C:\Users\miker\BowleyAI
# 2. Activate the virtual environment (The 'Safety' Layer)
venv\Scripts\activate
# 3. Launch the Neural Link
python main.py

Summary
StepAction1Generate a Gemini API key2Set up a Python virtual environment3Install google-genai and python-dotenv4Define the assistant's persona via system prompt5Add persistent memory via context files6Secure the API key using .env7Push to GitHub with a .gitignore in place
