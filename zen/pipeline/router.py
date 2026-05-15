from zen.models import ClassificationResult, RoutingResult


def route_ticket(classification: ClassificationResult) -> RoutingResult:
    if classification.urgency == "high" and classification.sentiment == "frustrated":
        queue = "escalation_queue"
    elif classification.category == "billing":
        queue = "billing_team"
    elif classification.category == "technical":
        queue = "tech_team"
    elif classification.category == "onboarding":
        queue = "implementation_team"
    else:
        queue = "general_support"

    sla = _sla_for_urgency(classification.urgency)
    return RoutingResult(queue=queue, sla=sla)


def _sla_for_urgency(urgency: str) -> str:
    if urgency == "high":
        return "2hr"
    if urgency == "medium":
        return "8hr"
    return "24hr"
