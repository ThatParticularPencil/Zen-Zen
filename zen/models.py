from __future__ import annotations

from typing import List, Literal

from pydantic import BaseModel

Category = Literal["billing", "onboarding", "technical", "policy", "general"]
Urgency = Literal["low", "medium", "high"]
Sentiment = Literal["neutral", "frustrated", "urgent", "positive"]
Vertical = Literal["summer camps", "greek life", "pet care", "nonprofits"]
Queue = Literal["escalation_queue", "billing_team", "tech_team", "implementation_team", "general_support"]


class Ticket(BaseModel):
    ticket_id: str
    subject: str
    body: str
    vertical: Vertical


class ClassificationResult(BaseModel):
    category: Category
    urgency: Urgency
    sentiment: Sentiment
    vertical: Vertical
    summary: str


class RoutingResult(BaseModel):
    queue: Queue
    sla: str


class ResponseResult(BaseModel):
    reply: str
    team: str
    sla: str


class KBArticle(BaseModel):
    title: str
    vertical: Vertical
    category: Category
    content: str


class SuggestedArticle(BaseModel):
    title: str
    description: str


class GapReport(BaseModel):
    missing_categories: List[Category]
    suggested_articles: List[SuggestedArticle]


class PipelineResult(BaseModel):
    ticket: Ticket
    classification: ClassificationResult
    routing: RoutingResult
    response: ResponseResult
