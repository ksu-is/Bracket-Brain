import json
from datetime import date
from flask import Flask

app = Flask(__name__)

def load_players():
    with open("players.json") as f:
        return json.load(f)

def get_daily_player():
    players = load_players()
    index = date.today().toordinal() % len(players)
    return players[index]

def compare_guess(guess, answer):
    result = {}
    for field in ["school", "conference", "position"]:
        result[field] = guess[field] == answer[field]
    result["correct"] = guess["name"] == answer["name"]
    return result

@app.route("/")
def home():
    return "Bracket Brain"

if __name__ == "__main__":
    app.run(debug=True)