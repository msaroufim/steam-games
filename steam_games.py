#!/usr/bin/env python3
"""Fetch all Steam games and playtimes for a user, sorted by play time."""

import json
import os
import sys
import urllib.request
import urllib.parse

def load_env():
    env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    if os.path.exists(env_path):
        with open(env_path) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, val = line.split("=", 1)
                    os.environ.setdefault(key.strip(), val.strip())

load_env()
STEAM_API_KEY = os.environ.get("STEAM_API_KEY")
VANITY_NAME = "msaroufim"


def resolve_vanity_url(vanity_name: str) -> str:
    """Resolve a Steam vanity URL name to a 64-bit Steam ID."""
    params = urllib.parse.urlencode({"key": STEAM_API_KEY, "vanityurl": vanity_name})
    url = f"https://api.steampowered.com/ISteamUser/ResolveVanityURL/v1/?{params}"
    with urllib.request.urlopen(url) as resp:
        data = json.loads(resp.read())
    if data["response"]["success"] != 1:
        sys.exit(f"Could not resolve vanity URL '{vanity_name}': {data['response']}")
    return data["response"]["steamid"]


def get_owned_games(steam_id: str) -> list[dict]:
    """Fetch all owned games with playtime info."""
    params = urllib.parse.urlencode({
        "key": STEAM_API_KEY,
        "steamid": steam_id,
        "include_appinfo": 1,
        "include_played_free_games": 1,
        "format": "json",
    })
    url = f"https://api.steampowered.com/IPlayerService/GetOwnedGames/v1/?{params}"
    with urllib.request.urlopen(url) as resp:
        data = json.loads(resp.read())
    return data["response"].get("games", [])


def main():
    if not STEAM_API_KEY:
        sys.exit("Set STEAM_API_KEY in .env or as an env var. Get one at https://steamcommunity.com/dev/apikey")

    steam_id = resolve_vanity_url(VANITY_NAME)
    games = get_owned_games(steam_id)
    games.sort(key=lambda g: g.get("playtime_forever", 0), reverse=True)

    lines = []
    for g in games:
        minutes = g.get("playtime_forever", 0)
        hours = minutes / 60
        name = g.get("name", f"AppID {g['appid']}")
        lines.append(f"{name} — {hours:.1f} hours")

    output = "\n".join(lines)
    print(output)

    with open("steam_games.txt", "w") as f:
        f.write(output + "\n")

    print(f"\n--- {len(games)} games total. Saved to steam_games.txt ---")


if __name__ == "__main__":
    main()
