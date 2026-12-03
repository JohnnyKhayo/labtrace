import requests
from bs4 import BeautifulSoup
from functools import lru_cache
from typing import List, Dict

HEADERS = {
    "User-Agent": "LabTrace/1.0 (educational project)"
}

GUIDELINES_URL = "https://www.dshs.texas.gov/laboratory-services/laboratory-testing-services-manual-introduction/guidelines-specimen-collection-submission"


@lru_cache(maxsize=1)
def fetch_guidelines() -> List[Dict[str, str]]:
    """Fetch and return basic structured guidelines. Cached in memory."""
    try:
        response = requests.get(GUIDELINES_URL, headers=HEADERS, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, "html.parser")
        results = []
        # Prefer headings inside the main content area
        main = soup.find("main") or soup.find("article") or soup


        for heading in main.find_all(["h2", "h3"]):
            title = heading.get_text(strip=True)
            if len(title) < 8 or "menu" in title.lower() or "skip" in title.lower():
                continue

            next_text = ""
            sibling = heading.find_next_sibling()
            if sibling:
                next_text = sibling.get_text(strip=True)[:500]

            if next_text or title:
                results.append({
                    "title": title,
                    "summary": next_text or "No additional text found.",
                    "source": GUIDELINES_URL
                })

        return results[:12]
    except requests.RequestException as e:
        return [{"title": "Network error", "summary": str(e), "source": GUIDELINES_URL}]
    except Exception as e:
        return [{"title": "Unexpected error", "summary": str(e), "source": GUIDELINES_URL}]