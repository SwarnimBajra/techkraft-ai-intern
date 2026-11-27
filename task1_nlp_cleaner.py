import json
import re
from collections import Counter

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

STOP_WORDS = {"the", "is", "on", "and", "do", "i", "my", "to",
              "from", "or", "can", "how", "what", "after"}

def stem(word):
    if len(word) > 5 and word.endswith("ing"):
        return word[:-3]
    if len(word) > 4 and word.endswith("ed"):
        return word[:-2]
    if len(word) > 3 and word.endswith("s") and not word.endswith("ss"):
        return word[:-1]
    return word

def preprocess_text(text):
    #lowercase the text (remember: assign the result)
    text = text.lower()
    #remove punctuation with re.sub (the "" version)
    text = re.sub(r"[^a-z0-9\s]", "", text)
    #split into a list of words (bare .split())
    words = text.split()
    #keep only words that are NOT in STOP_WORDS
    #(a list comprehension, or a for loop with an if)
    return [stem(w) for w in words if w not in STOP_WORDS]

def analyze_tickets(cleaned_tickets):
    category_counts = Counter()
    keyword_counts = Counter()
    records = []

    for ticket in cleaned_tickets:
        tokens = preprocess_text(ticket["query"])

        #add 1 to the count for this ticket's category
        category_counts[ticket["category"]] += 1
        #add all of this ticket's tokens to keyword_counts
        keyword_counts.update(tokens)

        records.append({**ticket, "tokens": tokens})

    print("Tickets per category:", dict(category_counts))
    print("Top 5 keywords:", keyword_counts.most_common(5))

    with open("data/cleaned_tickets.json", "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)

    return records

if __name__ == "__main__":
    tickets = load_tickets("data/support_tickets.json")
    cleaned = clean_tickets(tickets)
    analyze_tickets(cleaned)