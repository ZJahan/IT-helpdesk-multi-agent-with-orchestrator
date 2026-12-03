
from database import search_knowledge_base


# AGENT 1: TICKET CLASSIFICATION AGENT
class TicketClassificationAgent:

    name = "Ticket Classification Agent"

    KEYWORDS = {
        "network": [
            "wifi", "wi-fi", "internet", "network",
            "connection", "vpn"
        ],
        "hardware": [
            "laptop", "keyboard", "screen", "monitor",
            "battery", "mouse", "slow"
        ],
        "software": [
            "application", "app", "software", "install",
            "crash", "error", "login"
        ],
        "access": [
            "password", "locked", "access", "permission",
            "account"
        ],
        "email": [
            "email", "outlook", "mail", "mailbox"
        ],
    }

    def run(self, ticket_text):

        text = ticket_text.lower()

        scores = {
            category: sum(
                1 for word in words if word in text
            )
            for category, words in self.KEYWORDS.items()
        }

        category = max(scores, key=scores.get)

        if scores[category] == 0:
            category = "general"

        return {
            "agent": self.name,
            "category": category,
            "reason": (
                f"Matched the ticket description "
                f"to the '{category}' category."
            )
        }


# AGENT 2: PRIORITY ASSESSMENT AGENT
class PriorityAssessmentAgent:

    name = "Priority Assessment Agent"

    def run(self, ticket_text, category):

        text = ticket_text.lower()

        critical_terms = [
            "whole team",
            "entire department",
            "business stopped",
            "production down",
            "all users",
            "security breach"
        ]

        high_terms = [
            "cannot work",
            "unable to work",
            "urgent",
            "deadline",
            "completely down",
            "locked out"
        ]

        if any(term in text for term in critical_terms):

            priority = "Critical"
            reason = (
                "The description suggests a broad "
                "business or security impact."
            )

        elif any(term in text for term in high_terms):

            priority = "High"
            reason = (
                "The user reports being blocked from work "
                "or facing urgency."
            )

        elif category in ("network", "access"):

            priority = "Medium"
            reason = (
                "The issue affects access or connectivity "
                "but broad impact is not stated."
            )

        else:

            priority = "Low"
            reason = (
                "No strong urgency or broad business "
                "impact was detected."
            )

        return {
            "agent": self.name,
            "priority": priority,
            "reason": reason
        }


# AGENT 3: RESOLUTION AGENT
class ResolutionAgent:

    name = "Resolution Agent"

    def run(self, ticket_text, category):

        text = ticket_text.lower()

        # Identify undocumented or unusual issues.
        # These should not receive generic solutions.

        unknown_indicators = [
            "not documented",
            "undocumented",
            "unusual error",
            "customised internal application",
            "customized internal application",
            "unknown issue",
            "no documentation"
        ]

        if any(term in text for term in unknown_indicators):

            return {
                "agent": self.name,
                "knowledge_id": None,
                "solution_title": "Needs investigation",
                "solution": (
                    "No documented solution is available. "
                    "Escalate to IT support for investigation."
                ),
                "matched_category": None,
                "confidence": "low",
                "found": False
            }

        # Search the local knowledge base.

        matches = search_knowledge_base(
            category,
            ticket_text
        )

        if matches:

            best = matches[0]

            return {
                "agent": self.name,
                "knowledge_id": best["id"],
                "solution_title": best["title"],
                "solution": best["solution"],
                "matched_category": best["category"],
                "confidence": (
                    "medium" if len(matches) == 1 else "high"
                ),
                "found": True
            }

        # No matching article found.

        return {
            "agent": self.name,
            "knowledge_id": None,
            "solution_title": "Needs investigation",
            "solution": (
                "No matching knowledge-base article was found. "
                "Route this ticket to IT support for manual investigation."
            ),
            "matched_category": None,
            "confidence": "low",
            "found": False
        }


# AGENT 4: QUALITY AND ESCALATION AGENT
class QualityAndEscalationAgent:

    name = "Quality and Escalation Agent"

    def run(self, priority_result, resolution_result):

        reasons = []

        # Condition 1: Critical-priority ticket.

        if priority_result["priority"] == "Critical":

            reasons.append(
                "Critical-priority ticket"
            )

        # Condition 2: No matching knowledge-base solution.

        if not resolution_result["found"]:

            reasons.append(
                "No matching knowledge-base solution"
            )

        # Condition 3: Low-confidence recommendation.

        if resolution_result.get("confidence") == "low":

            reasons.append(
                "Low-confidence recommendation"
            )

        # Escalate if at least one condition is satisfied.

        escalate = len(reasons) > 0

        return {
            "agent": self.name,
            "escalate": escalate,
            "escalation_reasons": reasons,
            "quality_check": (
                "Passed with escalation"
                if escalate
                else "Passed"
            )
        }
