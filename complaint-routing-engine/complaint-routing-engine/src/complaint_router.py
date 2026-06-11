"""
complaint_router.py
Core routing engine for Customer Complaint Classification & Routing.
TCS & AMD AI Hackathon — AGENTS_004
"""

import re
import time
from datetime import datetime, timedelta
from typing import Dict, Tuple, List, Optional


# ─────────────────────────────────────────────────────────
# Configuration
# ─────────────────────────────────────────────────────────

CATEGORY_CONFIG: Dict[str, Dict] = {
    "Network": {
        "labels": ["network outage", "internet down", "slow speed", "connectivity issue"],
        "team": "Network_Support",
        "base_sla": 4,
        "escalation_team": "NOC_Team",
    },
    "Billing": {
        "labels": ["billing issue", "wrong charge", "overcharged", "refund request"],
        "team": "Billing_Team",
        "base_sla": 8,
        "escalation_team": "Finance_Escalation",
    },
    "Technical": {
        "labels": ["app crash", "login error", "technical bug", "software problem"],
        "team": "Technical_Support",
        "base_sla": 24,
        "escalation_team": "Engineering_L2",
    },
    "Account": {
        "labels": ["account suspended", "account access", "profile update"],
        "team": "Account_Management",
        "base_sla": 24,
        "escalation_team": "Senior_Account_Mgmt",
    },
    "Security": {
        "labels": ["unauthorized access", "account hacked", "fraud", "suspicious activity"],
        "team": "Security_Team",
        "base_sla": 1,
        "escalation_team": "CISO_Response",
    },
    "Service_Quality": {
        "labels": ["poor service", "bad experience", "long wait time"],
        "team": "Customer_Care",
        "base_sla": 12,
        "escalation_team": "CX_Leadership",
    },
    "Cancellation": {
        "labels": ["cancel subscription", "terminate service", "cancel account"],
        "team": "Retention_Team",
        "base_sla": 24,
        "escalation_team": "Senior_Retention",
    },
    "Field_Service": {
        "labels": ["technician visit", "installation problem", "on-site repair"],
        "team": "Field_Ops",
        "base_sla": 8,
        "escalation_team": "Field_Manager",
    },
}

PRIORITY_KEYWORDS: Dict[str, List[str]] = {
    "critical": [
        "unauthorized", "hacked", "fraud", "outage", "emergency",
        "security breach", "data breach", "compromised", "stolen"
    ],
    "high": [
        "urgent", "unacceptable", "still down", "multiple days",
        "entire building", "can't work", "work from home", "3 days", "48 hours"
    ],
    "medium": [
        "issue", "problem", "not working", "wrong", "error",
        "charged", "broken", "stopped", "failed"
    ],
    "low": [
        "request", "update", "change", "info", "inquiry",
        "question", "help", "need", "looking for"
    ],
}

PRIORITY_SLA_MULTIPLIERS: Dict[str, float] = {
    "Critical": 0.25,
    "High": 0.5,
    "Medium": 1.0,
    "Low": 2.0,
}


# ─────────────────────────────────────────────────────────
# Core Functions
# ─────────────────────────────────────────────────────────

def preprocess_text(text: str, max_length: int = 512) -> str:
    """Normalize and clean complaint text."""
    text = re.sub(r"[^\w\s.,!?'-]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text[:max_length]


def assess_priority(text: str) -> str:
    """Keyword-based priority scoring — fast and deterministic."""
    text_lower = text.lower()
    for priority, keywords in PRIORITY_KEYWORDS.items():
        if any(kw in text_lower for kw in keywords):
            return priority.capitalize()
    return "Medium"


def calculate_sla(category: str, priority: str) -> int:
    """Return adjusted SLA in hours based on category × priority."""
    base_sla = CATEGORY_CONFIG.get(category, {}).get("base_sla", 24)
    multiplier = PRIORITY_SLA_MULTIPLIERS.get(priority, 1.0)
    return max(1, int(base_sla * multiplier))


def route_to_team(category: str, priority: str) -> str:
    """Return team name. Escalate Critical cases to escalation team."""
    config = CATEGORY_CONFIG.get(category, {})
    if priority == "Critical":
        return config.get("escalation_team", config.get("team", "General_Support"))
    return config.get("team", "General_Support")


def build_result(
    complaint_id: str,
    text: str,
    category: str,
    confidence: float,
    created_at: Optional[datetime] = None,
    processing_start: Optional[float] = None,
) -> Dict:
    """Assemble the complete routing result dict."""
    if created_at is None:
        created_at = datetime.now()
    if processing_start is None:
        processing_start = time.time()

    priority = assess_priority(text)
    sla_hours = calculate_sla(category, priority)
    assigned_team = route_to_team(category, priority)
    sla_deadline = created_at + timedelta(hours=sla_hours)

    return {
        "complaint_id": complaint_id,
        "original_text": (text[:100] + "...") if len(text) > 100 else text,
        "predicted_category": category,
        "confidence": round(confidence, 3),
        "predicted_priority": priority,
        "sla_hours": sla_hours,
        "sla_deadline": sla_deadline.strftime("%Y-%m-%d %H:%M"),
        "assigned_team": assigned_team,
        "processing_ms": round((time.time() - processing_start) * 1000, 1),
        "processed_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
