import requests

API_KEY = "88be57654c44a8f892dc2204c8e0bba8"

def obtener_partidos():

    url = "https://v3.football.api-sports.io/fixtures"

    headers = {
        "x-apisports-key": API_KEY
    }

    params = {
        "league": 39,
        "season": 2024
    }

    response = requests.get(
        url,
        headers=headers,
        params=params
    )

    datos = response.json()

    partidos = []

    for partido in datos["response"]:

        partidos.append({
            "fecha": partido["fixture"]["date"][:10],
            "local": partido["teams"]["home"]["name"],
            "visitante": partido["teams"]["away"]["name"],
            "goles_local": partido["goals"]["home"],
            "goles_visitante": partido["goals"]["away"]
        })

    return partidos