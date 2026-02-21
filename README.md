# steam-games

Fetch and sort your Steam library by playtime. Outputs a plain text list you can feed into an AI for game recommendations.

## Setup

### 1. Get a Steam API Key

1. Go to https://steamcommunity.com/dev/apikey
2. Log in with your Steam account
3. You'll need Steam Guard enabled (via the Steam mobile app or email)
4. Enter any domain name (e.g. `localhost`) — it doesn't matter
5. Accept the terms and you'll get your API key

### 2. Configure

Create a `.env` file in this directory:

```
STEAM_API_KEY=your_key_here
```

### 3. Run

```bash
export $(cat .env) && python steam_games.py
```

This prints all your games sorted by playtime and saves the list to `steam_games.txt`.

## Output

One game per line, sorted by hours played:

```
Counter-Strike 2 — 842.3 hours
Dota 2 — 312.1 hours
...
```
