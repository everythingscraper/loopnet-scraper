"""LoopNet Scraper — Apify Actor client example.

Runs the deployed Actor for a single LoopNet search URL and prints the
top results sorted by asking price (descending).

Docs:
    https://apify.com/hotels-scrapers/loopnet-scraper
Token:
    https://console.apify.com/settings/integrations
"""

from __future__ import annotations

import os
import re

from apify_client import ApifyClient

ACTOR_ID = "hotels-scrapers/loopnet-scraper"


def _to_number(price: str | None) -> float:
    if not price:
        return 0.0
    digits = re.sub(r"[^\d.]", "", price)
    try:
        return float(digits)
    except ValueError:
        return 0.0


def run(token: str) -> None:
    client = ApifyClient(token)

    run_input = {
        "searchUrls": ["https://www.loopnet.com/search/office/dallas-tx/for-sale/"],
        "maxListings": 25,
        "proxyConfiguration": {
            "useApifyProxy": True,
            "apifyProxyGroups": ["RESIDENTIAL"],
            "apifyProxyCountry": "US",
        },
    }

    print(f"▶  starting {ACTOR_ID}")
    actor_run = client.actor(ACTOR_ID).call(run_input=run_input)
    print(f"   status={actor_run['status']}  run_id={actor_run['id']}")
    print(f"   console: https://console.apify.com/actors/runs/{actor_run['id']}\n")

    items = client.dataset(actor_run["defaultDatasetId"]).list_items().items
    items.sort(key=lambda i: _to_number(i.get("askingPrice")), reverse=True)

    print(f"top {min(5, len(items))} of {len(items)} listings by asking price\n")
    for item in items[:5]:
        print(f"   {item.get('askingPrice', '—'):>14}   {item.get('address', '—')}")

    print(f"\nfull dataset → https://api.apify.com/v2/datasets/{actor_run['defaultDatasetId']}/items?format=json")


if __name__ == "__main__":
    api_token = os.environ.get("APIFY_TOKEN")
    if not api_token:
        raise SystemExit("Set APIFY_TOKEN — see https://console.apify.com/settings/integrations")
    run(api_token)
