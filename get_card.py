import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")


headers = {
    "Authorization": f"Bearer {API_KEY}"
}

headers = {
    "Authorization": f"Bearer {API_KEY}"
}

url = "https://api.clashroyale.com/v1/cards"
response = requests.get(url, headers=headers)

with open("cards.json", "w", encoding="utf-8") as f:
    json.dump(response.json(), f, indent=2)

print("カード保存完了")