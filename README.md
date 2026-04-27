# LoopNet Scraper — Commercial Real Estate Listings (Apify Actor)

Scrape commercial real estate listings from **[LoopNet](https://www.loopnet.com)** at scale: addresses, asking prices, property types, broker contact info, listing URLs and more. Production-ready Akamai/CoStar bypass, US residential proxy rotation, and structured JSON output.

> 👉 Run it on Apify (no install): **[apify.com/hotels-scrapers/loopnet-scraper](https://apify.com/hotels-scrapers/loopnet-scraper)**

This repository contains a minimal **Python example** showing how to call the deployed Actor through the Apify API and pull results. The full scraper source lives on Apify.

## What this LoopNet scraper extracts

| Field | Description |
|---|---|
| `url` | Canonical LoopNet listing URL |
| `address` | Full property address |
| `askingPrice` | Listed asking price (string, raw from LoopNet) |
| `propertyType` | office / retail / industrial / multifamily / land / hospitality / specialty |
| `brokerContact` | Broker name, firm, phone, email when public |
| `description` | Listing description text |
| `images` | Photo URLs |
| `coordinates` | Lat/lng when published |

## Quick start — Python example

```bash
git clone https://github.com/everythingscraper/loopnet-scraper.git
cd loopnet-scraper
pip install -r requirements.txt
export APIFY_TOKEN=your_apify_token   # https://console.apify.com/settings/integrations
python main.py
```

`main.py` calls the Actor synchronously, waits for the run to finish, and prints the first 5 listings plus a link to the full dataset (JSON / CSV / Excel / XML).

## How to scrape LoopNet — input options

The Actor accepts either:

- **`searchUrls`** — paste any LoopNet search URL (e.g. `https://www.loopnet.com/search/office/dallas-tx/for-sale/`). Takes precedence.
- **`locations` + `propertyType`** — slug list like `["dallas-tx", "austin-tx"]` plus one of: `office`, `retail`, `industrial`, `multifamily`, `land`, `hospitality`, `specialty`.
- **`maxListings`** — cap the run (1–1000).
- **`proxyConfiguration`** — **US residential is required**. LoopNet blocks 100% of datacenter IPs.
- **`scrapflyApiKey`** — optional fallback for hardened Akamai pages.
- **`costarCookies`** — optional bring-your-own-cookies for CoStar-gated data.

Full schema: see the **[Input tab on Apify](https://apify.com/hotels-scrapers/loopnet-scraper/input-schema)**.

## Sample output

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

Datasets export as **JSON, CSV, Excel, HTML, or XML** from the Apify Storage tab or the Apify API.

## How much does it cost to scrape LoopNet?

Pay-per-result: **$4.00 per 1,000 listings**. The Apify Free plan ($5 platform credit) covers ≈ 1,250 LoopNet listings. The Starter plan ($49/mo) covers ≈ 12,250 listings. Pricing scales linearly.

## FAQ

**Does LoopNet have an official API?**
No public API. Scraping the public website is the only programmatic route for non-CoStar customers.

**Will datacenter or non-US residential proxies work?**
No. LoopNet (Akamai-protected) blocks them aggressively. Use `apifyProxyGroups: ["RESIDENTIAL"]` with `apifyProxyCountry: "US"`.

**Can I get CoStar-gated data (broker emails, sold comps)?**
Only if you supply your own CoStar session cookies via `costarCookies`. The scraper never logs cookie values.

**Why are some listings missing the broker phone?**
LoopNet hides contact info behind a click-to-reveal on hardened listings. The scraper resolves these where the residential proxy hand-shakes successfully.

**Can I run this on a schedule?**
Yes — use Apify's built-in **[Schedules](https://docs.apify.com/platform/schedules)** or trigger via the API/webhook from your own infra.

**Need a custom feature or a different field?**
Open an issue on this repo or contact us via the [Apify Actor page](https://apify.com/hotels-scrapers/loopnet-scraper).

## Other Apify Actors by everythingscraper

- 🏠 **[Airbnb Full-Data Scraper](https://github.com/everythingscraper/airbnb-scraper)** — STR metrics, ADR, RevPAR, 12-month calendar
- 🏨 **[Trip.com Hotel Scraper](https://github.com/everythingscraper/trip-hotel-scraper)** — hotel pricing across 51 countries
- 🏖️ **[Traveloka Hotel Scraper](https://github.com/everythingscraper/traveloka-hotel-scraper)** — Southeast Asia hotel data

## Is it legal to scrape LoopNet?

This scraper is intended for ethical use — market research, comp analysis, and aggregations of publicly available commercial real estate listings. It does not bypass paywalls or extract private user data. You are responsible for complying with LoopNet's Terms of Service, the CFAA, GDPR, and any other regulations that apply to your jurisdiction and use case. If unsure, consult your lawyers.

## License

MIT — see [LICENSE](./LICENSE).
