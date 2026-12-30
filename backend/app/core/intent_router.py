"""Deterministic customer intent & escalation threshold classifier."""
from dataclasses import dataclass


@dataclass(frozen=True)
class IntentAssessment:
    intent: str
    confidence: float
    escalate_to_human: bool


def classify_customer_intent(message: str) -> IntentAssessment:
    text = (message or "").strip().lower()
    if not text:
        return IntentAssessment(intent="empty", confidence=0.0, escalate_to_human=True)

    if any(k in text for k in ("order", "track", "shipment", "delivery", "#")):
        return IntentAssessment(intent="order_tracking", confidence=0.9, escalate_to_human=False)
    if any(k in text for k in ("refund", "return", "warranty", "exchange", "shipping")):
        return IntentAssessment(intent="store_policy", confidence=0.88, escalate_to_human=False)
    if any(k in text for k in ("pegboard", "shelf", "rack", "price", "stock", "buy", "color")):
        return IntentAssessment(intent="catalog_search", confidence=0.85, escalate_to_human=False)
    if any(k in text for k in ("fraud", "chargeback", "legal", "supervisor", "human")):
        return IntentAssessment(intent="human_escalation", confidence=0.95, escalate_to_human=True)

    return IntentAssessment(intent="general_uncertain", confidence=0.35, escalate_to_human=True)
