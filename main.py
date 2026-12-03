"""Command-line interface for the multi-agent helpdesk demo."""
import json
from orchestrator import HelpdeskOrchestrator

def print_report(result):
    print("\n" + "=" * 62)
    print("             MULTI-AGENT IT HELPDESK REPORT")
    print("=" * 62)
    print(f"Ticket ID: {result['ticket_id']}")
    c = result["classification"]
    p = result["priority"]
    r = result["resolution"]
    q = result["quality"]

    print("\n[Agent 1] Ticket Classification")
    print(f"Category : {c['category']}")
    print(f"Reason   : {c['reason']}")

    print("\n[Agent 2] Priority Assessment")
    print(f"Priority : {p['priority']}")
    print(f"Reason   : {p['reason']}")

    print("\n[Agent 3] Suggested Resolution")
    print(f"Article  : {r['solution_title']}")
    print(f"Solution : {r['solution']}")
    print(f"Confidence: {r['confidence']}")

    print("\n[Agent 4] Quality and Escalation")
    print(f"Check    : {q['quality_check']}")
    print(f"Escalate : {'YES' if q['escalate'] else 'NO'}")
    if q["escalation_reasons"]:
        print("Reasons  : " + "; ".join(q["escalation_reasons"]))

    print("\n[Orchestrator] Workflow completed and ticket saved to SQLite.")
    print("=" * 62)

def main():
    print("Multi-Agent IT Helpdesk Assistant")
    print("Try: 'My laptop cannot connect to office Wi-Fi'")
    print("Type 'exit' to quit.\n")
    orchestrator = HelpdeskOrchestrator()

    while True:
        ticket = input("Describe your IT issue: ").strip()
        if ticket.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break
        if not ticket:
            print("Please enter a ticket description.")
            continue
        result = orchestrator.run(ticket)
        print_report(result)

if __name__ == "__main__":
    main()
