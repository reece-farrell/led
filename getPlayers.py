import json
import ssl
import urllib.request
from datetime import date

import certifi

URL = "https://api.sleeper.app/v1/players/nfl"
OUTPUT_FILE = f"players_filtered_{date.today()}.json"

# Fetch the data, using certifi's certificates to avoid the macOS SSL error
context = ssl.create_default_context(cafile=certifi.where())
with urllib.request.urlopen(URL, context=context) as r:
    players = json.load(r)

# Keep only active players on a team, with the four fields you want
rows = [
    {
        "id": p["player_id"],
        "full_name": p.get("full_name") or f'{p.get("first_name", "")} {p.get("last_name", "")}'.strip(),
        "fantasy_positions": p["fantasy_positions"],
        "team": p["team"],
    }
    for p in players.values()
    if p.get("active") and p.get("team") and p.get("fantasy_positions")
]

# Write to a new file (the date in the name means each day gets its own file)
with open(OUTPUT_FILE, "w") as f:
    json.dump(rows, f, indent=2)

print(f"Saved {len(rows)} players to {OUTPUT_FILE}")