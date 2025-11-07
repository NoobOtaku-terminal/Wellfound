"""
OLX Car Cover Scraper
Scrapes car cover listings from OLX India and displays them in table format.
"""

import argparse
import logging
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Dict, List

from bs4 import BeautifulSoup


SEARCH_URL = "https://www.olx.in/items/q-{query}"


def configure_logging(verbosity: int) -> None:
    """Configure logging based on verbosity level."""
    level = logging.WARNING
    if verbosity == 1:
        level = logging.INFO
    elif verbosity >= 2:
        level = logging.DEBUG

    logging.basicConfig(
        level=level,
        format="%(levelname)s: %(message)s",
    )


def fetch_page(url: str) -> str:
    """Fetch HTML from OLX using curl."""
    if not shutil.which("curl"):
        raise RuntimeError("curl not found. Please install curl first.")
    
    cmd = ["curl", "-sS", "--http1.1", "-m", "30", url]
    
    logging.debug(f"Running: {' '.join(cmd)}")

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=35)
    except subprocess.TimeoutExpired:
        raise RuntimeError("Request timed out")
    
    if result.returncode != 0:
        raise RuntimeError(f"curl failed: {result.stderr.strip()}")

    logging.info(f"Fetched {len(result.stdout)} bytes")
    return result.stdout


def parse_listings(html: str) -> List[Dict[str, str]]:
    """Parse HTML and extract listing data."""
    soup = BeautifulSoup(html, "html.parser")
    listings = []

    cards = soup.select('li[data-aut-id^="itemBox"]')
    logging.info(f"Found {len(cards)} listings")

    for card in cards:
        title_elem = card.select_one('[data-aut-id="itemTitle"]')
        if not title_elem:
            continue
        
        price_elem = card.select_one('[data-aut-id="itemPrice"]')
        desc_elem = card.select_one('[data-aut-id="itemDetails"]')

        listings.append({
            "Title": title_elem.get_text(strip=True),
            "Description": desc_elem.get_text(strip=True) if desc_elem else "N/A",
            "Price": price_elem.get_text(strip=True) if price_elem else "N/A",
        })

    return listings


def print_table(rows: List[Dict[str, str]]) -> None:
    """Print listings in table format."""
    if not rows:
        print("No listings found.")
        return

    columns = ["Title", "Description", "Price"]
    widths = {col: len(col) for col in columns}

    for row in rows:
        for col in columns:
            widths[col] = max(widths[col], len(row.get(col, "")))

    header = " | ".join(col.ljust(widths[col]) for col in columns)
    separator = "-+-".join("-" * widths[col] for col in columns)

    print(header)
    print(separator)
    for row in rows:
        print(" | ".join(row.get(col, "").ljust(widths[col]) for col in columns))


def main():
    parser = argparse.ArgumentParser(
        description="Scrape OLX car cover listings"
    )
    parser.add_argument(
        "--query", 
        default="car-cover",
        help="Search query (use hyphens for spaces)"
    )
    parser.add_argument(
        "--max-rows",
        type=int,
        help="Limit number of results"
    )
    parser.add_argument(
        "--dump-html",
        type=Path,
        help="Save HTML to file"
    )
    parser.add_argument(
        "-v", "--verbose",
        action="count",
        default=0,
        help="Increase verbosity"
    )
    
    args = parser.parse_args()
    configure_logging(args.verbose)

    try:
        url = SEARCH_URL.format(query=args.query)
        logging.info(f"Fetching: {url}")
        
        html = fetch_page(url)
        listings = parse_listings(html)
        
        if args.max_rows:
            listings = listings[:args.max_rows]

        if args.dump_html:
            args.dump_html.write_text(html, encoding="utf-8")
            logging.info(f"Saved HTML to {args.dump_html}")

        print_table(listings)
        
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
