# AI Intern Take-Home Assignment

Python solutions for the TechKraft AI Intern assessment: ticket cleaning and NLP preprocessing (Part 1), a public API client with error handling (Part 2), and written answers on prompt engineering, RAG and AI safety (Part 3).

## Project structure

```
techkraft-ai-intern/
├── data/
│   ├── support_tickets.json     # input dataset
│   └── cleaned_tickets.json     # output of task 1
├── task1_nlp_cleaner.py         # Part 1
├── task2_api_client.py          # Part 2
├── ANSWERS.md                   # Part 3
├── requirements.txt
└── README.md
```

## Setup

Requires Python 3.11 or newer (developed on 3.11.9).

```bash
git clone https://github.com/SwarnimBajra/techkraft-ai-intern.git
cd techkraft-ai-intern

python -m venv venv

# Windows (PowerShell)
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

No API keys are needed.

## Running

### Part 1: ticket cleaning and NLP

```bash
python task1_nlp_cleaner.py
```

This will:
1. Load `data/support_tickets.json`.
2. Clean the tickets (`clean_tickets`): remove duplicate `ticket_id`s (keeping the first), drop tickets whose query is `None`, empty or whitespace-only, and strip HTML tags and extra whitespace.
3. Preprocess each query (`preprocess_text`): lowercase, remove punctuation, tokenize, remove stop words, apply simple suffix stemming.
4. Analyze (`analyze_tickets`): print tickets per category and the top 5 keywords, and save tokenized records to `data/cleaned_tickets.json`.

Expected output:

```
Tickets per category: {'IT': 3, 'HR': 2, 'Finance': 1}
Top 5 keywords: [('vpn', 2), ('day', 2), ('reset', 1), ('password', 1), ('urgent', 1)]
```

### Part 2: API client

```bash
python task2_api_client.py
```

Fetches `https://jsonplaceholder.typicode.com/posts` with a 10-second timeout, keeps the first 5 posts and reshapes each into `{doc_id, title, content, word_count}`. Requests start, success and failure are logged with timestamps.

If the request fails (timeout, connection error or a non-200 status), a warning is logged and 2 mock documents are returned, so downstream code does not crash.

**Testing the failure paths** (I tested each one by temporarily changing the code):
- 404: call `fetch_posts("https://jsonplaceholder.typicode.com/postsXYZ")` (the `HTTPError` branch).
- No connection: call `fetch_posts("https://nonexistent-domain-12345.com/posts")` (the `ConnectionError` branch).
- Timeout: temporarily set `timeout=0.001` (the `Timeout` branch).

All three logged a warning and returned the fallback documents.

### Part 3: written answers

See [ANSWERS.md](ANSWERS.md).

## Design decisions, assumptions and limitations

- **Deduplication:** a set of seen `ticket_id`s keeps the first occurrence in the original order, with O(1) lookups. A ticket skipped for a blank query is not added to the set, so a later valid ticket with the same ID would be kept. The spec does not say which behaviour is expected.
- **HTML and whitespace:** tags are replaced with a space (not removed) so neighbouring words do not merge, then whitespace is normalised with `" ".join(text.split())`.
- **Punctuation:** punctuation is deleted rather than replaced with a space. This keeps `Wi-Fi` as `wifi`, but it also turns `full-time` into `fulltime`, and could merge words separated only by punctuation (e.g. `reset/password`).
- **Stop words:** the predefined set from the assignment is used as a Python `set` for fast lookups. Stemming runs after stop-word removal because the stop list holds unstemmed words.
- **Stemming (bonus):** simple suffix rules (`ing`, `ed`, plain `s`) with length guards. They are crude: some words stem oddly (for example `speed` becomes `spe`). I chose them over nltk to avoid a dependency and to keep every line explainable.
- **Top 5 keywords:** the dataset is small (6 valid tickets), so only `vpn` and `day` repeat. The remaining three slots are ties at count 1, ordered by first appearance.
- **API client:** `raise_for_status()` is needed because `requests` does not raise on 404 or 500 responses by default.

## Challenges

- Understanding that string functions such as `re.sub()` return new strings (strings are immutable) and the result must be assigned.
- Confusing PowerShell and the Python shell when running commands.
- Getting `except` ordering and the fallback `return` right in the API client.