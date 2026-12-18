// Penny Records over plain HTTPS with fetch (Node 18+). Server-side only: the key must not reach a browser.
const API = "https://api.pennyrecords.com";
const headers = { Authorization: `Bearer ${process.env.PENNY_RECORDS_API_KEY}` };

const url = new URL(API + "/v1/flood/zone");
url.searchParams.set("address", "10 Ocean Ave, Milford, CT 06460");
const res = await fetch(url, { headers });
const answer = await res.json();
if (!res.ok) throw new Error(`${res.status}: ${answer.error} (charged: ${answer.charged})`);
console.log(answer);
console.log("Sources:", answer.sources);
