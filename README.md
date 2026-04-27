# LoopNet Scraper — Commercial Real Estate Listings (Apify Actor)

Pull asking prices, broker contacts, addresses, and property details from **[LoopNet](https://www.loopnet.com)** at deal-flow scale. Production-grade Akamai bypass via US residential proxies, optional ScrapFly fallback, and structured JSON ready for your CRE underwriting model.

🔗 **Run it on Apify (zero-install):** https://apify.com/hotels-scrapers/loopnet-scraper

This repo is a small **Python client example** that fires the Actor over the Apify API and prints the top results sorted by asking price.

## Why this exists

LoopNet is the largest publicly indexed CRE marketplace in North America — and the only programmatic way in (without a CoStar enterprise contract) is scraping. This Actor handles the hard parts: residential US IPs, Akamai's `_abck` cookie ladder, click-to-reveal broker contacts, and de-dup across paginated search results. You provide a search URL; it provides a clean dataset.

## Output fields

| Field | What it is |
|---|---|
| `url` | Canonical LoopNet listing URL |
| `address` | Full property address |
| `askingPrice` | Listed asking price (string, raw — parse if needed) |
| `propertyType` | office · retail · industrial · multifamily · land · hospitality · specialty |
| `brokerContact` | `{name, firm, phone, email}` when public |
| `description` | Full listing description |
| `images` | Photo URLs |
| `coordinates` | Lat/lng when published |

## Quick start

```bash
git clone https://github.com/everythingscraper/loopnet-scraper.git
cd loopnet-scraper
pip install -r requirements.txt
APIFY_TOKEN=your_token python main.py
```

The script ranks the top 5 office listings in Dallas by asking price and prints them. Get your API token at https://console.apify.com/settings/integrations.

## Input options at a glance

- 🔗 `searchUrls` — paste any LoopNet search URL (takes precedence over the slug-based fields).
- 📍 `locations` + `propertyType` — slug list (`["dallas-tx", "austin-tx"]`) plus one of the seven types.
- 🔢 `maxListings` — hard cap (1–1000).
- 🌐 `proxyConfiguration` — **US residential is required**. LoopNet blocks 100 % of datacenter IPs.
- 🛡️ `scrapflyApiKey` — optional Akamai fallback for hardened pages.
- 🍪 `costarCookies` — bring-your-own session cookies for CoStar-gated fields.

Full schema lives on the **[Apify Input tab](https://apify.com/hotels-scrapers/loopnet-scraper/input-schema)**.

## Sample dataset row

```json
{
  "url": "https://www.loopnet.com/Listing/123-Main-St-Dallas-TX/12345678/",
  "address": "123 Main St, Dallas, TX 75201",
  "askingPrice": "$2,450,000",
  "propertyType": "office",
  "brokerContact": {
    "name": "Jane Doe",
    "firm": "CBRE",
    "phone": "+1-214-555-0100"
  },
  "scrapedAt": "2026-04-27T10:00:00Z"
}
```

Export the run as **JSON, CSV, Excel, HTML, or XML** from Apify Storage — or pull via the Apify API.

## Pricing

Pay-per-result: **$4.00 per 1,000 listings.**

| Apify plan | Monthly credit | ≈ LoopNet listings |
|---|---|---|
| Free | $5 | 1,250 |
| Starter | $49 | 12,250 |
| Scale | $499 | 124,750 |

## FAQ

**Is there a LoopNet API?** No public one. CoStar-tier customers have private feeds; everyone else scrapes.

**Will residential non-US proxies work?** No. Akamai geo-fences hard. Pin `apifyProxyCountry: "US"`.

**How fresh is the data?** Live — every run hits LoopNet directly. Schedule it for daily comp pulls.

**Can I get sold-comp / leased-comp data?** Only via `costarCookies` BYOC injection. The free LoopNet tier doesn't expose comps.

**Why is broker phone sometimes missing?** Click-to-reveal hardening on a fraction of listings. The Actor resolves most of them on retry.

**Can I trigger this from Make / n8n / Zapier / a webhook?** Yes — the Actor exposes first-party integrations and a standard webhook on dataset created.

## Other Apify Actors

- 🏠 [Airbnb Scraper](https://github.com/everythingscraper/airbnb-scraper) — STR metrics, ADR, RevPAR, 12-month calendar
- 🏨 [Trip.com Hotel Scraper](https://github.com/everythingscraper/trip-hotel-scraper) — hotel pricing across 51 countries
- 🏖️ [Traveloka Hotel Scraper](https://github.com/everythingscraper/traveloka-hotel-scraper) — Southeast Asia hotel data
- 📊 [Moz Domain Authority Checker](https://github.com/everythingscraper/moz-domain-authority-checker) — DA / PA / backlinks at scale

## Legality

This Actor reads only publicly visible LoopNet listings. It does not bypass authentication or harvest private user data. Listings frequently include personal data (broker names, phones) — that data is regulated by GDPR / CCPA / local equivalents. Use it for legitimate CRE research and consult counsel where relevant.

## License

MIT — see [LICENSE](./LICENSE).
