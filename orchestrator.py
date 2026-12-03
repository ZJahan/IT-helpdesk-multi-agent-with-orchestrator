"""Central orchestrator: controls execution order and passes agent outputs."""
from agents import (
    TicketClassificationAgent,
    PriorityAssessmentAgent,
    ResolutionAgent,
    QualityAndEscalationAgent,
)
from database import save_ticket

class HelpdeskOrchestrator:
    def __init__(self):
        self.classifier = TicketClassificationAgent()
        self.priority_agent = PriorityAssessmentAgent()
        self.resolution_agent = ResolutionAgent()
        self.quality_agent = QualityAndEscalationAgent()

    def run(self, ticket_text):
        # Step 1: classify the employee's issue.
        classification = self.classifier.run(ticket_text)

        # Step 2: assess urgency using the category from Agent 1.
        priority = self.priority_agent.run(
            ticket_text, classification["category"]
        )

        # Step 3: find a suggested fix in the local SQLite knowledge base.
        resolution = self.resolution_agent.run(
            ticket_text, classification["category"]
        )

        # Step 4: validate the result and decide whether to escalate.
        quality = self.quality_agent.run(priority, resolution)

        result = {
            "classification": classification,
            "priority": priority,
            "resolution": resolution,
            "quality": quality,
        }
        result["ticket_id"] = save_ticket(ticket_text, result)
        return result
