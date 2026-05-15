# Zen: AI-Powered Ticket Intelligence
![table](https://github.com/ThatParticularPencil/Zen-Zen/blob/main/Screenshot%202026-05-15%20at%205.07.48%E2%80%AFPM.png)

A prototype demonstrating AI-driven customer support automation across Togetherwork's multi-vertical.

---

## Overview

Zen simulates how AI can intelligently handle high-volume, repetitive support work.
This demo processes 16 realistic customer support tickets across four distinct verticals (summer camps, Greek life, pet care, nonprofits) and shows:

- **Ticket classification** via LLM (category, urgency, sentiment, vertical inference)
- **Rule-based intelligent routing** to the right support queue with SLA assignment
- **Automated response drafting** with context-aware KB article matching
- **Knowledge gap analysis**, identifying which support categories lack documentation
- **Production-ready fallbacks** — the pipeline succeeds even when the LLM API is down

---

## Project Structure

```
zen/
├── main.py              # Entry point: orchestrates the full pipeline
├── config.py            # LLM client, prompts, JSON parsing, .env loading
├── models.py            # Pydantic schemas for all data types
├── data/
│   └── tickets.py       # 16 tickets (4 verticals)
├── kb/
│   └── articles.py      # 10 KB articles with vertical/category tags
└── pipeline/
    ├── classifier.py    # LLM: extract category, urgency, sentiment, summary
    ├── router.py        # Pure Python: route to queue, assign SLA
    ├── responder.py     # LLM: draft professional response + find KB match
    └── gap_finder.py    # LLM: analyze ticket summaries, suggest new KB articles
└── ui/
    └── dashboard.py     # Rich terminal dashboard: table + response panels + gap report
```

---

## The Pipeline

1. **Classify** each ticket using an LLM: extract category (billing, onboarding, technical, policy, general), urgency (low/medium/high), sentiment (neutral/frustrated/urgent/positive), and a summary.

2. **Route** based on classification rules:
   - High urgency + frustrated → escalation_queue
   - Billing → billing_team
   - Technical → tech_team
   - Onboarding → implementation_team
   - Everything else → general_support
   - SLA: high=2hr, medium=8hr, low=24hr

3. **Respond** by drafting a professional, empathetic reply under 150 words. The LLM receives:
   - The ticket text
   - Classification results
   - A matching KB article (if one exists for the vertical+category)

![respond](https://github.com/ThatParticularPencil/Zen-Zen/blob/main/Screenshot%202026-05-15%20at%205.22.06%E2%80%AFPM.png)

4. **Find KB gaps** by sending all ticket summaries + KB article titles to an LLM in one call and asking: "Which categories have no KB coverage?" Suggests 3 new article titles.

5. **Dashboard** displays:
   - A table: all 16 tickets with ID, vertical, category, urgency (color-coded), sentiment, assigned queue, SLA
   - For each ticket: the drafted response + team + SLA metadata
   - At the bottom: KB gap report with suggested articles

---

## Installation & Usage

### Requirements

- `groq` — LLM API client
- `pydantic` — data validation & type safety
- `rich` — terminal UI rendering
- `python-dotenv` — environment variable loading

### Setup

```bash
# 1. Install dependencies
pip install groq pydantic rich python-dotenv

# 2. Copy .env template
cp .env.example .env

# 3. Add your API key to .env
# GROQ_API_KEY="gsk_..."
# Get a free key at https://console.groq.com
```

### Run

```bash
python main.py
```

**Output:** A rich terminal dashboard showing:
- 16-row table with all ticket metadata
- 16 response panels (one per ticket)
- KB gap report with suggested new articles

### Fallback Mode

If the Groq API key is missing or the API fails, the pipeline **still completes** using rule-based classification:

```python
# zen/pipeline/classifier.py includes heuristics like:
if "pay" in text or "invoice" in text:
    category = "billing"
if "urgent" in text or "asap" in text:
    urgency = "high"
```
