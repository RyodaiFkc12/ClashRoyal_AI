import json
import pandas as pd
import ast

# カード一覧読み込み
with open("cards.json", "r", encoding="utf-8") as f:
    cards_data = json.load(f)

card_names = [card["name"] for card in cards_data["items"]]
print("カード種類数:", len(card_names))

# 対戦データ読み込み
df = pd.read_csv("battles.csv")

X = []
y = []

for _, row in df.iterrows():
    deckA = ast.literal_eval(row["deckA"])
    deckB = ast.literal_eval(row["deckB"])

    vector = []

    # deckAカード
    for card in card_names:
        vector.append(1 if card in deckA else 0)

    # deckBカード
    for card in card_names:
        vector.append(1 if card in deckB else 0)

    X.append(vector)
    y.append(1 if row["winner"] == "A" else 0)

import numpy as np

X = np.array(X)
y = np.array(y)

print("入力データ形状:", X.shape)
print("正解データ形状:", y.shape)

np.save("X.npy", X)
np.save("y.npy", y)

print("前処理完了！")