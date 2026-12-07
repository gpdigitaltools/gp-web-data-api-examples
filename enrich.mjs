const HOST = "gp-digital-web-data-api-2.p.rapidapi.com";
const headers = { "x-rapidapi-key": process.env.RAPIDAPI_KEY, "x-rapidapi-host": HOST };

async function call(path, url) {
  const r = await fetch(`https://${HOST}${path}?${new URLSearchParams({ url })}`, { headers });
  await new Promise((done) => setTimeout(done, 7000)); // the free plan allows 10 requests per minute
  if (r.ok) return r.json();
  console.error(`  ${url}${path}: HTTP ${r.status}`);
  return {};
}

for (const domain of ["plausible.io", "basecamp.com", "allbirds.com"]) {
  const c = await call("/contacts", domain);
  const t = await call("/tech-stack", domain);
  console.log({
    domain,
    email: c.primaryEmail,
    phone: c.phones?.[0],
    linkedin: c.socials?.linkedin?.[0],
    technologies: t.technologies,
  });
}
