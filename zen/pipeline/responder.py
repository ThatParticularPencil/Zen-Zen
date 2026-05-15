from typing import List, Optional

from pydantic import ValidationError

from zen import config
from zen.models import KBArticle, ClassificationResult, ResponseResult, RoutingResult, Ticket


def draft_response(
    ticket: Ticket,
    classification: ClassificationResult,
    routing: RoutingResult,
    kb_articles: List[KBArticle],
) -> ResponseResult:
    kb_article = _find_relevant_article(classification, kb_articles)
    kb_text = (
        f"{kb_article.title}: {kb_article.content}"
        if kb_article
        else "No relevant knowledge base article was found."
    )

    prompt = config.RESPONSE_PROMPT.format(
        subject=ticket.subject,
        body=ticket.body,
        category=classification.category,
        urgency=classification.urgency,
        sentiment=classification.sentiment,
        vertical=classification.vertical,
        summary=classification.summary,
        kb_text=kb_text,
    )

    try:
        raw = config.call_claude(prompt)
        payload = config.load_json_payload(raw)
        response = ResponseResult(**payload)
        return response
    except (ValueError, ValidationError, RuntimeError) as exc:  # pragma: no cover
        print(f"⚠️  Response draft failed for {ticket.ticket_id}: {exc}")
        return _fallback_response(ticket, classification, routing, kb_article, exc)


def _find_relevant_article(
    classification: ClassificationResult, kb_articles: List[KBArticle]
) -> Optional[KBArticle]:
    matches = [
        article
        for article in kb_articles
        if article.vertical == classification.vertical
        and article.category == classification.category
    ]
    if matches:
        return matches[0]

    vertical_matches = [article for article in kb_articles if article.vertical == classification.vertical]
    return vertical_matches[0] if vertical_matches else None


def _fallback_response(
    ticket: Ticket,
    classification: ClassificationResult,
    routing: RoutingResult,
    kb_article: Optional[KBArticle],
    error: Exception,
) -> ResponseResult:
    kb_note = (
        f"I\'m referencing the article '{kb_article.title}' to help resolve your inquiry."
        if kb_article
        else "I\'m looking into your request and will follow up with next steps."
    )

    reply = (
        f"Hi there,\n\nThank you for reaching out about '{ticket.subject}'. "
        f"I understand this is important and I\'m reviewing the details now. {kb_note} "
        f"A member of our team will respond with the next steps as soon as possible."
    )

    return ResponseResult(reply=reply, team=routing.queue, sla=routing.sla)
