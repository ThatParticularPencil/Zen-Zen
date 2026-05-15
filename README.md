# Zen: AI-Powered Ticket Intelligence

**A portfolio project demonstrating AI-driven customer support automation across Togetherwork's multi-vertical SaaS ecosystem.**

---

## Overview

Zen simulates how AI can intelligently handle high-volume, repetitive support work—exactly the kind of automation Togetherwork is building to empower its 70,000+ customers.

This demo processes 16 realistic customer support tickets across four distinct verticals (summer camps, Greek life, pet care, nonprofits) and shows:

- **Ticket classification** via LLM (category, urgency, sentiment, vertical inference)
- **Rule-based intelligent routing** to the right support queue with SLA assignment
- **Automated response drafting** with context-aware KB article matching
- **Knowledge gap analysis** identifying which support categories lack documentation
- **Production-ready fallbacks** — the pipeline succeeds even when the LLM API is down

All ticket data is simulated but realistic, and the pipeline runs end-to-end with a rich terminal dashboard showing results.

---

## Why This Project?

At Togetherwork, we solve operational challenges for member-based organizations by automating the work that scales friction: **onboarding, support, billing, and member engagement.**

Zen demonstrates practical experience with:

✅ **LLM integrations** — calling Groq/Claude API with structured outputs  
✅ **Prompt engineering** — designing prompts that extract consistent JSON from unstructured text  
✅ **Workflow orchestration** — chaining multiple AI calls (classify → route → respond → gap-find)  
✅ **Graceful degradation** — rule-based fallback logic when APIs are unavailable  
✅ **Multi-vertical abstraction** — handling tickets across 4 different customer types with a single pipeline  
✅ **Production thinking** — type hints, Pydantic validation, error handling, environment config  

This is the kind of thinking Togetherwork needs as it scales AI into its portfolio of 30+ brands.

---

## Project Structure

```
zen/
├── main.py              # Entry point: orchestrates the full pipeline
├── config.py            # LLM client, prompts, JSON parsing, .env loading
├── models.py            # Pydantic schemas for all data types
├── data/
│   └── tickets.py       # 16 hardcoded fake tickets (4 verticals)
├── kb/
│   └── articles.py      # 10 fake KB articles with vertical/category tags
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

4. **Find KB gaps** by sending all ticket summaries + KB article titles to an LLM in one call and asking: "Which categories have no KB coverage?" Suggests 3 new article titles.

5. **Dashboard** displays:
   - A table: all 16 tickets with ID, vertical, category, urgency (color-coded), sentiment, assigned queue, SLA
   - For each ticket: the drafted response + team + SLA metadata
   - At the bottom: KB gap report with suggested articles

---

## Key Design Decisions

| Decision | Rationale |
|----------|-----------|
| **Groq API** | Fast, cost-effective alternative to enterprise APIs; Mixtral-8x7b is production-grade for this workload |
| **Structured JSON outputs** | Pydantic validation ensures data integrity; LLM prompts explicitly request JSON |
| **Rule-based routing** | No LLM needed—simple, deterministic, fast; if classification is correct, routing is guaranteed |
| **Fallback logic** | Every LLM call is wrapped in try/except; if API fails, keyword-based heuristics still work |
| **Vertical abstraction** | 4 verticals, but the pipeline is generic—scales to 30+ Togetherwork brands |
| **KB matching** | Finds articles by vertical + category; if none match, falls back to vertical-only match |
| **Single gap-finder call** | Efficient: one API call processes all 16 summaries rather than 16 separate calls |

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

This ensures the demo is always runnable locally without external dependencies.

---

## How This Relates to Togetherwork

### 1. **Multi-Vertical Thinking**
Zen handles 4 verticals (camps, Greek life, pet care, nonprofits) with a single pipeline. Togetherwork operates 30+ brands—the architecture scales.

### 2. **AI as Infrastructure**
The pipeline chains multiple LLM calls (classify → respond → gap-find) to solve a real problem: reducing support backlog. This is exactly what Togetherwork needs across PSA, PMO, and managed services functions.

### 3. **Operator Mindset**
The dashboard is built for operations teams, not data scientists. It shows actionable results: Which queue? What's the SLA? What's the response? What KB articles are missing?

### 4. **Production Readiness**
- Type hints throughout
- Pydantic validation
- Error handling + fallbacks
- Environment config (not hardcoded secrets)
- Structured logging

### 5. **Zendesk Integration Pattern**
The responder logic (ticket + classification + KB match → professional response) maps directly to the Zendesk workflow Togetherwork is building for customer support automation.

---

## Example Output

```
                    Zen Ticket Intelligence Dashboard                    
┏━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━┳━━━━━━━┳━━━━━━━━┳━━━━━━━━┳━━━━┓
┃ Ticket ID ┃ Vertical┃ Category┃Urgency┃Sentiment┃ Queue   ┃SLA ┃
┡━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━╇━━━━━━━╇━━━━━━━━╇━━━━━━━━╇━━━━┩
│ ZEN-001   │ summer  │ billing │ low   │ neutral │billing_ │24hr│
│           │ camps   │         │       │         │team     │    │
├───────────┼─────────┼─────────┼───────┼─────────┼─────────┼────┤
│ ZEN-002   │ summer  │ billing │ high  │ neutral │billing_ │ 2hr│
│           │ camps   │         │       │         │team     │    │
... (14 more rows)
```

Each ticket also shows a drafted response panel like:

```
╭─────────────────── ZEN-001 • summer camps ─────────────────────╮
│ Hi there,                                                       │
│                                                                 │
│ Thank you for reaching out about 'Summer camp registration     │
│ payment failed'. I understand this is important and I'm        │
│ reviewing the details now. I'm referencing the article 'Camp   │
│ Payment and Refund Policy' to help resolve your inquiry.       │
│                                                                 │
│ Team: billing_team  |  SLA: 24hr                               │
╰─────────────────────────────────────────────────────────────────╯
```

---

## Technologies & Skills Demonstrated

| Skill | Implementation |
|-------|---|
| **LLM API Integration** | Groq client with error handling |
| **Prompt Engineering** | Structured JSON extraction, role-based prompts |
| **Data Validation** | Pydantic models with strict type hints |
| **Python Best Practices** | Type hints, exception handling, environment config |
| **Workflow Design** | Multi-step pipeline with fallback logic |
| **Terminal UI** | Rich library for formatted tables & panels |
| **Testing Mindset** | Syntax validation, local fallback testing |

---

## Next Steps (For Togetherwork Context)

This demo is a foundation. In a real Togetherwork implementation, you'd:

1. **Connect to Zendesk API** — read real tickets, write responses, auto-tags
2. **Add more verticals** — extend to all 30+ brands with vertical-specific KB bases
3. **Integrate with PSA/PMO tools** — feed classification + routing into Monday.com
4. **Build dashboard in React** — expose to ops teams in a web UI instead of terminal
5. **Add metric tracking** — measure SSAT improvement, backlog reduction, time-to-first-response
6. **Deploy to production** — containerize, add monitoring, set up CI/CD

---

## Questions?

This project is built to show I understand:

- How to ship AI features, not just experiment with models
- How to abstract across multiple customer verticals  
- How to design for operations teams, not ML engineers
- How to think about fallback logic and production resilience

Feel free to reach out — I'd love to discuss how this architecture applies to Togetherwork's 70,000+ customers.
