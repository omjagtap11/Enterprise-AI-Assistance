import json
import os

TICKET_FILE = "tickets.json"


def load_tickets():
    if not os.path.exists(TICKET_FILE):
        return []

    with open(TICKET_FILE, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []


def save_tickets(tickets):
    with open(TICKET_FILE, "w") as file:
        json.dump(tickets, file, indent=4)


def create_ticket(issue):
    tickets = load_tickets()

    ticket_id = f"TKT-{len(tickets)+1:03}"

    ticket = {
        "ticket_id": ticket_id,
        "issue": issue,
        "status": "Open"
    }

    tickets.append(ticket)

    save_tickets(tickets)

    return ticket

