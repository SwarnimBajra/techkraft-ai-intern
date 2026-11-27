import json
import re

def load_tickets(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def clean_tickets(tickets):
    seen = set()
    cleaned = []
    
    for ticket in tickets:
        if ticket["ticket_id"] in seen:
            continue

        query = ticket["query"]
        if query is None or query.strip() == "":
            continue

        query = re.sub(r"<[^>]+>", " ", query)
        query = " ".join(query.split())

        seen.add(ticket["ticket_id"])
        cleaned.append({**ticket, "query": query})

    return cleaned

if __name__ == "__main__":
    tickets = load_tickets("data/support_tickets.json")
    cleaned = clean_tickets(tickets)
    print(len(cleaned))
    for t in cleaned:
        print(t)