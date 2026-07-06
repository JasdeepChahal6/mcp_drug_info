# Medication MCP App

A CLI application that uses MCP (Model Context Protocol) to connect Claude AI to the OpenFDA drug database. Ask questions about any medication and get accurate FDA-sourced information.

## What it does
Ask natural language questions about medications and get real-time FDA information including uses, warnings, dosage, and side effects.

Example questions:
- "What is fluticasone?"
- "What are the side effects of ibuprofen?"
- "What is Ozempic used for?"
- "What is the dosage for amoxicillin?"

## Tech Stack
- Python
- Anthropic API (Claude Haiku)
- MCP (Model Context Protocol)
- OpenFDA API (free, no key required)
- Docker

## Setup

### Option 1 — Run with Python

1. Clone the repo: `git clone https://github.com/JasdeepChahal6/mcp_drug_info.git`
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `source venv/Scripts/activate` (Windows) or `source venv/bin/activate` (Mac/Linux)
4. Install dependencies: `pip install -r requirements.txt`
5. Create a `.env` file with your API key: `ANTHROPIC_API_KEY=your_anthropic_key`
6. Run the app: `python client.py`

### Option 2 — Run with Docker

1. Clone the repo: `git clone https://github.com/JasdeepChahal6/mcp_drug_info.git`
2. Create a `.env` file with your API key: `ANTHROPIC_API_KEY=your_anthropic_key`
3. Build the image: `docker build -t mcp-drug-info .`
4. Run the container: `docker run -it --env-file .env mcp-drug-info`

## How it works

User asks question → Claude reads available tools → Claude calls get_drug_info tool → MCP server hits OpenFDA API (three tier fallback search) → FDA data returned to Claude → Claude formats response for user

## Project Structure

- `server.py` — MCP server, exposes FDA drug lookup tool
- `client.py` — connects to server, handles Claude conversation
- `Dockerfile` — containerization instructions
- `.dockerignore` — keeps secrets out of Docker image
- `.env` — your API key (not committed)
- `requirements.txt` — project dependencies
- `README.md` — this file

## Note
This app provides general FDA drug information for educational purposes only. Always consult a healthcare professional before making any medical decisions.