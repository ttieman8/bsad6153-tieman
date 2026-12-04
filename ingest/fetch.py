import json
import os
import time
import requests

BASE_URL = "https://api.opendota.com/api"
TARGET = 600

os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/sample", exist_ok=True)

path = "data/raw/matches.json"
unique_matches = {}

if os.path.exists(path):
    with open(path) as f:
        for match in json.load(f):
            unique_matches[match["match_id"]] = match

print(f"Starting with {len(unique_matches)} unique matches")

cursor = min(unique_matches) if unique_matches else None

for i in range(30):
    if len(unique_matches) >= TARGET:
        break

    params = {}
    if cursor is not None:
        params["less_than_match_id"] = cursor

    try:
        response = requests.get(
            f"{BASE_URL}/publicMatches",
            params=params,
            timeout=30
        )

        if response.status_code == 429:
            print("Rate limited. Waiting 60 seconds...")
            time.sleep(60)
            continue

        response.raise_for_status()
        matches = response.json()

        if not matches:
            break

        for match in matches:
            unique_matches.setdefault(match["match_id"], match)

        next_cursor = min(m["match_id"] for m in matches)

        with open(path, "w") as f:
            json.dump(list(unique_matches.values()), f, indent=2)

        print(f"Batch {i+1}: {len(unique_matches)} unique matches", flush=True)

        if cursor is not None and next_cursor >= cursor:
            print("Pagination stopped advancing.")
            break

        cursor = next_cursor
        time.sleep(3)

    except requests.exceptions.RequestException as e:
        print("Request failed:", e)
        time.sleep(10)

all_matches = list(unique_matches.values())

if all_matches:
    with open(path, "w") as f:
        json.dump(all_matches, f, indent=2)

    with open("data/sample/sample_match.json", "w") as f:
        json.dump(all_matches[0], f, indent=2)

response = requests.get(f"{BASE_URL}/heroes", timeout=30)
response.raise_for_status()
heroes = response.json()

with open("data/raw/heroes.json", "w") as f:
    json.dump(heroes, f, indent=2)

print(f"Saved {len(all_matches)} unique matches")
print(f"Saved {len(heroes)} heroes")
