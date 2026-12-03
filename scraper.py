
import logging
import re

import requests
from bs4 import BeautifulSoup, Tag


logger = logging.getLogger(__name__)

HEADERS = {
    "User-Agent": "LabTrace/1.0 (educational project)"
}

GUIDELINES_URL = (
    "https://www.dshs.texas.gov/laboratory-services/"
    "laboratory-testing-services-manual-introduction/"
    "guidelines-specimen-collection-submission"
)

HEADING_TAGS = {"h2", "h3", "h4"}

CONTENT_TAGS = {
    "p",
    "ul",
    "ol",
    "table",
    "blockquote"
}


def clean_text(text: str) -> str:
    """Normalize whitespace in extracted text."""
    return re.sub(r"\s+", " ", text).strip()


def extract_guideline_sections(
    main: Tag
) -> list[dict[str, str]]:
    """Extract heading sections and their associated content."""

    elements = main.find_all(
        ["h2", "h3", "h4", "p", "ul", "ol", "table", "blockquote"]
    )

    results = []
    seen_sections = set()

    current_title = None
    content_parts = []

    def save_section():
        if not current_title:
            return

        summary = clean_text(" ".join(content_parts))

        # Do not save sections without textual content.
        if not summary:
            return

        # Avoid identical sections appearing more than once.
        section_key = (current_title.casefold(), summary.casefold())

        if section_key in seen_sections:
            return

        seen_sections.add(section_key)

        results.append({
            "title": current_title,
            "summary": summary,
            "source": GUIDELINES_URL
        })

    for element in elements:

        if element.name in HEADING_TAGS:
            title = clean_text(element.get_text(" ", strip=True))

            # Empty headings are ignored.
            if not title:
                continue

            save_section()

            current_title = title
            content_parts = []
            continue

        if not current_title:
            continue

        # Avoid extracting nested lists twice.
        if element.name in {"ul", "ol"}:
            if element.find_parent(["ul", "ol"]):
                continue

        # Avoid extracting table content twice.
        if element.name != "table" and element.find_parent("table"):
            continue

        text = clean_text(element.get_text(" ", strip=True))

        if text and (
            not content_parts or text != content_parts[-1]
        ):
            content_parts.append(text)

    save_section()

    return results


def fetch_guidelines() -> list[dict[str, str]]:
    """Retrieve and extract laboratory guidelines."""

    try:
        response = requests.get(
            GUIDELINES_URL,
            headers=HEADERS,
            timeout=15
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.content, "html.parser")

        main = soup.find("main") or soup.find("article")

        if main is None:
            logger.error("Main content area was not found.")

            return [{
                "title": "Extraction error",
                "summary": "Could not locate the webpage's main content.",
                "source": GUIDELINES_URL
            }]

        results = extract_guideline_sections(main)

        if not results:
            logger.warning("No guideline sections were extracted.")

            return [{
                "title": "Extraction error",
                "summary": "No guideline sections could be extracted.",
                "source": GUIDELINES_URL
            }]

        return results

    except requests.RequestException:
        logger.exception("Failed to retrieve DSHS guidelines.")

        return [{
            "title": "Network error",
            "summary": "Unable to retrieve the DSHS webpage.",
            "source": GUIDELINES_URL
        }]

    except Exception:
        logger.exception("Unexpected error while extracting guidelines.")

        return [{
            "title": "Extraction error",
            "summary": "An unexpected error occurred during extraction.",
            "source": GUIDELINES_URL
        }]