# Multi-Agent IT Helpdesk Assistant

A small, CPU-only Python project demonstrating four specialised agents and a central orchestrator.

## What it demonstrates

- **Ticket Classification Agent:** categorises a ticket.
- **Priority Assessment Agent:** estimates urgency and impact.
- **Resolution Agent:** searches a local knowledge base.
- **Quality and Escalation Agent:** checks the proposed answer and decides whether escalation is needed.
- **Helpdesk Orchestrator:** coordinates the agents, passes their outputs between steps, and saves the final result.

## Requirements

- Python 3.9 or later
- No GPU, CUDA, API key, model download, or third-party Python package required.
- Uses Python standard library and SQLite.

## Run on Windows

1. Extract the ZIP file.
2. Open Command Prompt in the extracted `multi_agent_helpdesk` folder.
3. Run:

   ```bash
   python --version
   python main.py
   ```

4. Enter a sample ticket, for example:

   `My laptop cannot connect to office Wi-Fi`

5. Type `exit` to stop.

## Run on macOS or Linux

Open Terminal in the project folder and run:

```bash
python3 main.py
```

## Rebuild the sample database

The project already includes `data/helpdesk.db`. To recreate it:

```bash
python seed_db.py
```

This resets the database and inserts synthetic sample tickets and knowledge-base articles.

## Try these test inputs

1. `My laptop is running very slowly`
2. `I cannot connect to office Wi-Fi`
3. `I forgot my password and cannot log in`
4. `Outlook is not synchronising my emails`
5. `The entire department has lost network access and business is stopped`
6. `I have an unusual issue with an internal tool that is not listed`

The last example should demonstrate the escalation path when no useful knowledge-base answer is found.

## Inspect the database

The SQLite database is at `data/helpdesk.db`. Open it with a free SQLite browser, or use Python:

```python
import sqlite3

conn = sqlite3.connect("data/helpdesk.db")
for row in conn.execute("SELECT * FROM tickets"):
    print(row)
conn.close()
```

## Architecture note

This is an intentionally small, transparent **agentic-workflow demonstration**. The agents are independent Python components with distinct responsibilities; the orchestrator coordinates their execution and data hand-offs. The starter version uses deterministic rules and a local knowledge base rather than a generative language model. This makes it reproducible and easy to understand on a CPU-only laptop. It demonstrates multi-agent orchestration, but it does not claim autonomous LLM reasoning.

## Suggested extensions

- Add a conditional retry when the quality agent rejects a recommendation.
- Add a human approval step before closing a ticket.
- Replace keyword matching with a small local language model later, if desired.
- Add a Streamlit interface after the command-line version works.
