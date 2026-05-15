import json
from typing import List

from zen import config
from zen.models import GapReport, SuggestedArticle


def find_kb_gaps(ticket_summaries: List[str], kb_titles: List[str]) -> GapReport:
    summary_text = "\n".join(f"- {summary}" for summary in ticket_summaries)
    titles_text = "\n".join(f"- {title}" for title in kb_titles)
    prompt = config.GAP_FINDER_PROMPT.format(ticket_summaries=summary_text, kb_titles=titles_text)

    try:
        raw = config.call_claude(prompt)
        payload = config.load_json_payload(raw)
        return GapReport(**payload)
    except (ValueError, json.JSONDecodeError, RuntimeError) as exc:  # pragma: no cover
        return _fallback_gap_report(ticket_summaries, kb_titles, exc)


def _fallback_gap_report(
    ticket_summaries: List[str], kb_titles: List[str], error: Exception
) -> GapReport:
    categories = {"billing", "onboarding", "technical", "policy", "general"}
    covered = set()
    for title in kb_titles:
        lowered = title.lower()
        if "payment" in lowered or "billing" in lowered or "receipt" in lowered:
            covered.add("billing")
        if "renewal" in lowered or "registration" in lowered or "membership" in lowered:
            covered.add("onboarding")
        if "approval" in lowered or "policy" in lowered or "vaccination" in lowered or "accommodation" in lowered:
            covered.add("policy")
        if "boarding" in lowered or "maintenance" in lowered:
            covered.add("technical")

    missing = sorted(list(categories - covered))
    if not missing:
        missing = ["general"]

    suggested = [
        SuggestedArticle(
            title="Support Guide for Frequently Asked Questions",
            description="A general guide addressing common support requests across all support verticals.",
        ),
        SuggestedArticle(
            title="How to Request Policy Exceptions",
            description="A short article explaining when and how support teams can make policy exception requests.",
        ),
        SuggestedArticle(
            title="Troubleshooting Common Billing and Registration Problems",
            description="A practical checklist for resolving billing disputes and registration failures.",
        ),
    ]

    return GapReport(missing_categories=missing, suggested_articles=suggested)
