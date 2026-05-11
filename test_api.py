import requests
import csv
import time
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")


headers = {
    "Authorization": f"Bearer {API_KEY}"
}

top_players = [
    "#UYL8820RJ", # Flash Light
    "#UJRR9RJUL", # Dess
    "#2UJ2QQJJP", # Takuma
    "#LPRR9P",    # RUBIZALEZ
    "#G9YV9GR8R", # Mohamed Light
    "#9CPCC890",  # adriel
    "#208R8PQJP9",# Tanjiro
    "J0VU9CGP",   # Dominik
    "#YJPPGL00",  # Wallace
    "#20PRCUJ0LR",#Ijihu
    "#V0L800PUJ", #Betfas
    "#GR9L9V2LU", #CAPGUN
    "#2CLV2RP0",  #Mugi
]

with open("battles.csv", "a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)

    for tag in top_players:
        print("取得中:", tag)

        url = f"https://api.clashroyale.com/v1/players/%23{tag[1:]}/battlelog"
        response = requests.get(url, headers=headers)
        battles = response.json()

        for battle in battles:
            try:
                deckA = [card["name"] for card in battle["team"][0]["cards"]]
                deckB = [card["name"] for card in battle["opponent"][0]["cards"]]

                crownsA = battle["team"][0]["crowns"]
                crownsB = battle["opponent"][0]["crowns"]
                winner = "A" if crownsA > crownsB else "B"

                writer.writerow([deckA, deckB, winner])

            except:
                continue

        time.sleep(1)  # API制限対策

print("収集完了！")