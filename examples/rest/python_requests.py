"""Penny Records over plain HTTPS with requests. export PENNY_RECORDS_API_KEY=pr_live_..."""
import os

import requests

API = "https://api.pennyrecords.com"
session = requests.Session()
session.headers["Authorization"] = "Bearer " + os.environ["PENNY_RECORDS_API_KEY"]

# Check a business before paying it
r = session.get(API + "/v1/packs/verify", params={"name": "lakeway pool", "state": "TX", "kind": "contractor"})
r.raise_for_status()
answer = r.json()
print(answer)
print("Sources:", answer.get("sources"))

# A town or county at a glance
print(session.get(API + "/v1/packs/area", params={"place": "Naperville", "state": "IL"}).json())
