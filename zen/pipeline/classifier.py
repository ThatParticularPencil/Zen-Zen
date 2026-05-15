import json
from typing import Any

from pydantic import ValidationError

from zen import config
from zen.models import ClassificationResult, Ticket


def classify_ticket(ticket: Ticket) -> ClassificationResult:
    prompt = config.CLASSIFIER_PROMPT.format(subject=ticket.subject, body=ticket.body)

    try:
        raw = config.call_claude(prompt)
        payload = config.load_json_payload(raw)
        return ClassificationResult(**payload)
    except (ValueError, ValidationError, RuntimeError, json.JSONDecodeError) as exc:  # pragma: no cover
        return _fallback_classification(ticket, error=exc)


def _fallback_classification(ticket: Ticket, error: Exception) -> ClassificationResult:
    text = f"{ticket.subject} {ticket.body}".lower()
    category = _infer_category(text)
    urgency = _infer_urgency(text)
    sentiment = _infer_sentiment(text)
    vertical = _infer_vertical(text, ticket.vertical)
    summary = _fallback_summary(ticket)

    return ClassificationResult(
        category=category,
        urgency=urgency,
        sentiment=sentiment,
        vertical=vertical,
        summary=summary,
    )


def _infer_vertical(text: str, default_vertical: str) -> str:
    if "camp" in text or "registration" in text and "summer" in text:
        return "summer camps"
    if "fraternity" in text or "sorority" in text or "chapter" in text or "housing" in text:
        return "greek life"
    if "pet" in text or "boarding" in text or "vaccination" in text or "dog" in text or "cat" in text:
        return "pet care"
    if "donation" in text or "membership" in text or "nonprofit" in text or "event registration" in text:
        return "nonprofits"
    return default_vertical


def _infer_category(text: str) -> str:
    if any(keyword in text for keyword in ["pay", "invoice", "billing", "dues", "refund", "receipt"]):
        return "billing"
    if any(keyword in text for keyword in ["register", "registration", "renew", "join", "sign up", "membership"]):
        return "onboarding"
    if any(keyword in text for keyword in ["error", "issue", "login", "website", "maintenance", "problem"]):
        return "technical"
    if any(keyword in text for keyword in ["policy", "approval", "allergy", "vaccination", "cancel", "cancellation"]):
        return "policy"
    return "general"


def _infer_urgency(text: str) -> str:
    if any(keyword in text for keyword in ["urgent", "asap", "immediately", "today", "need to cancel"]):
        return "high"
    if any(keyword in text for keyword in ["soon", "next week", "within"]):
        return "medium"
    return "low"


def _infer_sentiment(text: str) -> str:
    if any(keyword in text for keyword in ["frustrated", "angry", "disappointed", "upset", "mistake"]):
        return "frustrated"
    if any(keyword in text for keyword in ["urgent", "immediately", "asap"]):
        return "urgent"
    if any(keyword in text for keyword in ["thank", "thanks", "appreciate", "great"]):
        return "positive"
    return "neutral"


def _fallback_summary(ticket: Ticket) -> str:
    body = ticket.body.strip()
    if "." in body:
        return body.split(".")[0].strip()
    return ticket.subject.strip()
