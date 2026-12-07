import csv, os, time, httpx

HOST = "gp-digital-web-data-api-2.p.rapidapi.com"
HEADERS = {"x-rapidapi-key": os.environ["RAPIDAPI_KEY"], "x-rapidapi-host": HOST}
DOMAINS = ["plausible.io", "basecamp.com", "allbirds.com"]


def call(path, url):
    r = httpx.get(f"https://{HOST}{path}", headers=HEADERS, params={"url": url}, timeout=60)
    time.sleep(7)  # the free plan allows 10 requests per minute
    if r.is_success:
        return r.json()
    print(f"  {url}{path}: HTTP {r.status_code}")
    return {}


with open("companies.csv", "w", newline="", encoding="utf-8") as f:
    out = csv.writer(f)
    out.writerow(["domain", "email", "phone", "linkedin", "technologies"])
    for domain in DOMAINS:
        c, t = call("/contacts", domain), call("/tech-stack", domain)
        row = [domain, c.get("primaryEmail"), next(iter(c.get("phones", [])), None),
               next(iter(c.get("socials", {}).get("linkedin", [])), None), ", ".join(t.get("technologies", []))]
        out.writerow(row)
        print(*row, sep=" | ")
