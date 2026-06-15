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

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/mcp_drug_info.git
cd mcp_drug_info
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/Scripts/activate  # Windows
source venv/bin/activate       # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your ANTHROPIC_API_KEY=your_anthropic_key

### 5. Run the app
```bash
python client.py
```
