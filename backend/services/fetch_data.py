import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = "https://api.football-data.org/v4"

headers = {"X-Auth-Token": API_KEY}

def get_players_from_team(team_id: int):
    url = f"{BASE_URL}/teams/{team_id}"
    response = requests.get(url, headers=headers)
    data = response.json()

    players = []
    for player in data.get("squad", []):
        players.append({
            "name": player["name"],
            "position": player["position"],
            "age": player.get("dateOfBirth", "N/A"),
            "nationality": player["nationality"]
        })
    return players
