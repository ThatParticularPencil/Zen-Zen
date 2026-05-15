import json
import os
from typing import Any

try:
    import anthropic
except ImportError:  # pragma: no cover
    anthropic = None

ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")
ANTHROPIC_MODEL = "claude-sonnet-4-20250514"
ANTHROPIC_MAX_TOKENS = 450

CLASSIFIER_PROMPT = """
You are an AI support ticket intelligence assistant.
Analyze the support ticket and return only valid JSON with keys:
- category: one of billing, onboarding, technical, policy, general
- urgency: low, medium, high
- sentiment: neutral, frustrated, urgent, positive
- vertical: one of summer camps, greek life, pet care, nonprofits
- summary: one sentence describing the issue

Ticket:
Subject: {subject}
Body: {body}
"""

RESPONSE_PROMPT = """
You are an empathetic customer support agent.
Draft a professional, empathetic customer-facing reply under 150 words.
Do not include the assigned team or SLA in the reply body.
Return only valid JSON with keys:
- reply: the customer response text
- team: the assigned support team name
- sla: the assigned SLA

Ticket:
Subject: {subject}
Body: {body}

Classification:
Category: {category}
Urgency: {urgency}
Sentiment: {sentiment}
Vertical: {vertical}
Summary: {summary}

Relevant KB article:
{kb_text}
"""

GAP_FINDER_PROMPT = """
You are an AI analyst.
Given ticket summaries and existing knowledge base article titles, identify which ticket categories have no matching KB coverage.
Suggest 3 new article titles with one-line descriptions.
Return only valid JSON with keys:
- missing_categories: a list of categories missing KB coverage
- suggested_articles: a list of objects with title and description

Ticket summaries:
{ticket_summaries}

KB article titles:
{kb_titles}
"""


def get_anthropic_client() -> Any:
    if not ANTHROPIC_API_KEY:
        raise RuntimeError("Missing ANTHROPIC_API_KEY environment variable")

    client_cls = getattr(anthropic, "Anthropic", None) or getattr(anthropic, "Client", None)
    if client_cls is None:
        raise RuntimeError("Unsupported Anthropic SDK installation")

    return client_cls(api_key=ANTHROPIC_API_KEY)


def _extract_completion_text(response: Any) -> str:
    if isinstance(response, dict):
        return response.get("completion") or response.get("text") or ""
    return getattr(response, "completion", None) or getattr(response, "text", None) or str(response)


def call_claude(prompt: str, max_tokens: int = ANTHROPIC_MAX_TOKENS) -> str:
    client = get_anthropic_client()

    if hasattr(client, "completions"):
        response = client.completions.create(model=ANTHROPIC_MODEL, prompt=prompt, max_tokens=max_tokens)
    elif hasattr(client, "create"):
        response = client.create(model=ANTHROPIC_MODEL, prompt=prompt, max_tokens_to_sample=max_tokens)
    else:
        raise RuntimeError("Unsupported Anthropic client APIs")

    text = _extract_completion_text(response)
    if not text:
        raise RuntimeError("No completion text returned from Claude")
    return text.strip()


def load_json_payload(raw: str) -> dict:
    raw = raw.strip()
    start = raw.find("{")
    end = raw.rfind("}")
    if start == -1 or end == -1:
        raise ValueError("Could not find JSON object in Claude response")
    payload = raw[start:end + 1]
    return json.loads(payload)
