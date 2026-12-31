#!/usr/bin/env bash
# Penny Records over plain HTTPS. export PENNY_RECORDS_API_KEY=pr_live_...
set -euo pipefail
API=https://api.pennyrecords.com
AUTH="Authorization: Bearer ${PENNY_RECORDS_API_KEY:?set PENNY_RECORDS_API_KEY}"

# Free: which tool answers this?
curl -sG -H "$AUTH" "$API/v1/catalog/find" --data-urlencode "q=is this contractor licensed in Florida"

# Flood zone for an address
curl -sG -H "$AUTH" "$API/v1/flood/zone" --data-urlencode "address=10 Ocean Ave, Milford, CT 06460"

# Four years of annual financials for a public company
curl -s -H "$AUTH" "$API/v1/sec/financials/NVDA?period=annual&periods=4"

# Is this product under recall?
curl -sG -H "$AUTH" "$API/v1/product-safety/check" --data-urlencode "product=stroller" --data-urlencode "brand=Graco"

# Your own rows go in a POST body, never the URL
curl -s -H "$AUTH" -H "Content-Type: application/json" "$API/v1/enrich/list" \
  -d '{"rows":[{"id":"a1","name":"Acme Widgets LLC","address":"350 Fifth Ave, New York, NY 10118"}]}'
