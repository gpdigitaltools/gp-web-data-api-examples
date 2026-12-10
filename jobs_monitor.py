import json, os, pathlib, httpx
HOST = "gp-digital-web-data-api-2.p.rapidapi.com"
HEADERS = {"x-rapidapi-key": os.environ["RAPIDAPI_KEY"], "x-rapidapi-host": HOST}
store = pathlib.Path("seen.json")
seen = set(json.loads(store.read_text()) if store.exists() else [])
try:
    for company in ["https://jobs.lever.co/palantir", "https://jobs.ashbyhq.com/ramp"]:
        r = httpx.get(f"https://{HOST}/jobs", headers=HEADERS, params={"company": company, "keywords": "engineer", "limit": 500}, timeout=60)
        for job in r.raise_for_status().json()["jobs"]:
            if str(job["jobId"]) not in seen:
                print(job["company"], "|", job["title"], "|", job["location"], "|", job["url"])
                seen.add(str(job["jobId"]))
finally:  # save what was printed, even if a later request fails
    tmp = store.with_suffix(".tmp")
    tmp.write_text(json.dumps(sorted(seen)))
    tmp.replace(store)  # atomic: seen.json is never left half-written
