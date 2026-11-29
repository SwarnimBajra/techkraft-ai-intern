import logging
import requests

URL = "https://jsonplaceholder.typicode.com/posts"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

FALLBACK_DOCS = [
    {"doc_id": 0, "title": "Mock document 1",
     "content": "Fallback content used when the API is unavailable.", "word_count": 8},
    {"doc_id": -1, "title": "Mock document 2",
     "content": "Second fallback document so downstream code keeps working.", "word_count": 9},
]


def transform_post(post):
    return {
        "doc_id": post["id"],
        "title": post["title"].strip(),
        "content": post["body"].replace("\n", " ").strip(),
        "word_count": len(post["body"].split()),
    }


def fetch_posts(url=URL):
    logger.info("Request started: %s", url)
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        posts = response.json()
        docs = [transform_post(p) for p in posts[:5]]
        logger.info("Request succeeded: %d documents", len(docs))
        return docs
    except requests.exceptions.Timeout:
        logger.warning("Request timed out. Using fallback documents.")
    except requests.exceptions.ConnectionError:
        logger.warning("Connection error. Using fallback documents.")
    except requests.exceptions.HTTPError as e:
        logger.warning("Bad HTTP status (%s). Using fallback documents.", e)
    return FALLBACK_DOCS


if __name__ == "__main__":
    for doc in fetch_posts():
        print(doc)