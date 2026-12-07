# GP Digital Web Data API: examples

Python and Node examples for the [GP Digital Web Data API](https://rapidapi.com/gpdigitaltools/api/gp-digital-web-data-api-2), one REST API for public web data in clean JSON.

| Endpoint | What you get |
|---|---|
| `GET /jobs` | Open jobs of a company from Greenhouse, Lever and Ashby |
| `GET /shopify` | Products, prices, discounts and availability of a Shopify store |
| `GET /tech-stack` | CMS, e-commerce, analytics, ad pixels, chat and payment tools of a website |
| `GET /contacts` | Emails, phones and social links a company publishes on its own site |

## Setup

1. Subscribe to the free plan on [RapidAPI](https://rapidapi.com/gpdigitaltools/api/gp-digital-web-data-api-2) (50 requests per month).
2. Set your key as the `RAPIDAPI_KEY` environment variable. Never commit it.
3. Python: `pip install httpx`. Node: version 18 or newer, no dependencies.

## Examples

| File | What it does | Requests per run |
|---|---|---|
| `jobs_monitor.py` / `.mjs` | Prints engineering jobs not seen in earlier runs | 2 |
| `enrich.py` / `.mjs` | Contacts and tech stack for three domains (Python writes `companies.csv`) | 6 |

```bash
python jobs_monitor.py
node enrich.mjs
```

## Bulk runs without code (Apify)

- [Greenhouse, Lever & Ashby Jobs Scraper + Monitor](https://apify.com/gpdigital/greenhouse-lever-ashby-jobs-scraper)
- [Website Contact Extractor](https://apify.com/gpdigital/website-contact-lead-extractor)
- [Website Tech Stack Detector](https://apify.com/gpdigital/website-tech-stack-detector-signals)

## Use the data responsibly

Some sites block automated requests. Check each site's terms before republishing data. Addresses published on a website can belong to a person: follow the privacy and anti-spam laws that apply to you.
