from fastapi import FastAPI
from services.fetch_data import get_players_from_team


app = FastAPI()

""" #endpoint de prueba
@app.get("/players")
def get_players():
    return [
        {"name": "Erling Haaland", "age": 23, "position": "FW", "goals": 36 },
        {"name": "Jude Bellingham", "age": 20, "position": "MF", "goals": 12 },
    ] """

@app.get("/players/{team_id}")
def fetch_players(team_id: int):
        return get_players_from_team(team_id)