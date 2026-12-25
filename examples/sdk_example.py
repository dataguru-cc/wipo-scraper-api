"""WIPO scraper API: DataGuru Python SDK example.

Runs DataGuru's WIPO APIs and prints the JSON they return:
  - WIPO Law Details: $0.0015 per successful request ($1.50 per 1,000)
  - WIPO Trademark & IP Law Search: $0.0018 per successful request ($1.80 per 1,000)
  - WIPO Trademark Details: $0.0018 per successful request ($1.80 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py wipo-law-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def wipo_law_details(dg):
    """WIPO Law Details: Extract full IP legislation, treaty, or judicial decision metadata and PDF links from WIPO Lex."""
    return dg.call(
        "wipo-law-details",
        target="https://www.wipo.int/wipolex/en/legislation/details/11262",
    )


def wipo_search(dg):
    """WIPO Trademark & IP Law Search: Search WIPO Madrid Monitor international trademarks and WIPO Lex IP legislation, treaties, and judgments by keyword or registration number."""
    return dg.call(
        "wipo-search",
        query="copyright",
    )


def wipo_trademark_details(dg):
    """WIPO Trademark Details: Extract international trademark registration details, designated countries, classes, and real-time transaction history from WIPO Madrid Monitor."""
    return dg.call(
        "wipo-trademark-details",
        target="652471",
    )


EXAMPLES = {
    "wipo-law-details": wipo_law_details,
    "wipo-search": wipo_search,
    "wipo-trademark-details": wipo_trademark_details,
}
DEFAULT = ['wipo-law-details', 'wipo-search', 'wipo-trademark-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
