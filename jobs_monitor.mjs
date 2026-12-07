import { existsSync, readFileSync, writeFileSync } from "node:fs";

const HOST = "gp-digital-web-data-api-2.p.rapidapi.com";
const headers = { "x-rapidapi-key": process.env.RAPIDAPI_KEY, "x-rapidapi-host": HOST };
const seen = new Set(existsSync("seen.json") ? JSON.parse(readFileSync("seen.json")) : []);

for (const company of ["https://jobs.lever.co/palantir", "https://jobs.ashbyhq.com/ramp"]) {
  const query = new URLSearchParams({ company, keywords: "engineer", limit: "500" });
  const r = await fetch(`https://${HOST}/jobs?${query}`, { headers });
  if (!r.ok) throw new Error(`${r.status} ${await r.text()}`);
  for (const job of (await r.json()).jobs) {
    if (!seen.has(String(job.jobId))) console.log([job.company, job.title, job.location, job.url].join(" | "));
    seen.add(String(job.jobId));
  }
}
writeFileSync("seen.json", JSON.stringify([...seen]));
