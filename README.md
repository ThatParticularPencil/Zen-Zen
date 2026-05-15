# Zen Zen
AI-powered ticket intelligence demo for Zendesk.

This portfolio project simulates how Claude can triage, route, and draft responses to customer support tickets.

## Project structure

- `zen/main.py` - entry point for the sequential ticket pipeline
- `zen/config.py` - prompts, Anthropic config, and JSON helpers
- `zen/models.py` - Pydantic models for ticket processing
- `zen/data/tickets.py` - hardcoded fake ticket dataset across four verticals
- `zen/pipeline/classifier.py` - Claude-based ticket classification with fallback
- `zen/pipeline/router.py` - rule-based routing and SLA assignment
- `zen/pipeline/responder.py` - Claude-based customer reply drafting with KB context
- `zen/pipeline/gap_finder.py` - KB gap analysis for uncovered ticket categories
- `zen/kb/articles.py` - fake knowledge base article library
- `zen/ui/dashboard.py` - rich terminal dashboard displaying results

## Requirements

- `groq`
- `pydantic`
- `rich`
- `python-dotenv`

## Setup

1. Install dependencies:

```bash
pip install groq pydantic rich python-dotenv
```

2. Create a `.env` file in the project root:

```bash
cp .env.example .env
```

3. Add your Groq API key to `.env`:

```
GROQ_API_KEY="your_groq_api_key_here"
```

You can get a free Groq API key at [console.groq.com](https://console.groq.com).

## Usage

Run the demo:

```bash
python main.py
```

If the Groq call fails or the API key is missing, rule-based fallback logic will still process tickets locally.
