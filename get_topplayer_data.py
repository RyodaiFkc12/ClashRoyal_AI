import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")

headers = {
    "Authorization": f"Bearer {API_KEY}"
}

clan_tags = ['#RVQ2CVQP', '#PY0CLCQG', '#89PQ0CY', '#GC902JQ9', '#QCPR9Q9R', '#L2CRYCJQ', '#CVUUGJJ', '#LPRY8PLJ', '#LCQJUY9P', '#YVUJG998', '#G2UC2LPU', '#L2Q8RJQ9', '#YQU888YY', '#2G0PJYC', '#RYP0JGC9', '#V8R08L', '#QP98JR0', '#L0Q2JJ2P', '#YRCRRUQU', '#R0VUC0JL', '#UV20VVU', '#9V88C00', '#2UVG20G', '#LRCC2L8', '#GYG28VG8', '#P928RGVP', '#RR9GPGYJ', '#GLPUQ90G', '#L2RVQRLY', '#2L0LU0V', '#PPR0UGRV', '#R9R8RPLY', '#R2LGPPVU', '#8RV9L280', '#QJQ88C0U', '#LCV222RG', '#22P2JPG', '#G2PV0YC8', '#GP2RPLYP', '#GV8J9U', '#LLG80QP0', '#Q0QUP22P', '#PP8VCPGJ', '#82CRQ8C', '#QVCYURR', '#22GQVQ9', '#Q8GUGVJ2', '#RLGGLRR2', '#G09G2P99', '#GQ828CU2']

player_tags = []

for tag in clan_tags:
    print("クラン取得:", tag)

    url = f"https://api.clashroyale.com/v1/clans/%23{tag[1:]}/members"
    response = requests.get(url, headers=headers)
    data = response.json()

    for member in data["items"]:
        player_tags.append(member["tag"])

print("プレイヤー数:", len(player_tags))