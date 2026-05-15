from typing import List

from zen.data.tickets import TICKETS
from zen.kb.articles import KB_ARTICLES
from zen.models import PipelineResult
from zen.pipeline.classifier import classify_ticket
from zen.pipeline.gap_finder import find_kb_gaps
from zen.pipeline.responder import draft_response
from zen.pipeline.router import route_ticket
from zen.ui.dashboard import render_dashboard


def main() -> None:
    pipeline_results: List[PipelineResult] = []

    for ticket in TICKETS:
        classification = classify_ticket(ticket)
        routing = route_ticket(classification)
        response = draft_response(ticket, classification, routing, KB_ARTICLES)
        pipeline_results.append(
            PipelineResult(
                ticket=ticket,
                classification=classification,
                routing=routing,
                response=response,
            )
        )

    ticket_summaries = [
        f"{result.classification.category}: {result.classification.summary}"
        for result in pipeline_results
    ]
    kb_titles = [article.title for article in KB_ARTICLES]
    gap_report = find_kb_gaps(ticket_summaries, kb_titles)

    render_dashboard(pipeline_results, gap_report)


if __name__ == "__main__":
    main()
