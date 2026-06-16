from flask import Flask, render_template

app = Flask(__name__)

# EQUIPOS
equipos = [
    {"nombre": "México", "imagen": "mx.png"},
    {"nombre": "Argentina", "imagen": "arge.png"},
    {"nombre": "Brasil", "imagen": "br.png"},
    {"nombre": "Francia", "imagen": "fr.png"},
    {"nombre": "España", "imagen": "esp.png"},
    {"nombre": "Alemania", "imagen": "ale.png"},
    {"nombre": "Portugal", "imagen": "portu.png"},
    {"nombre": "Inglaterra", "imagen": "ingla.png"}
]

# GRUPOS
grupos = {
    "Grupo A": ["México", "Canadá", "Estados Unidos", "Costa Rica"],
    "Grupo B": ["Argentina", "Brasil", "Uruguay", "Chile"],
    "Grupo C": ["Francia", "España", "Alemania", "Portugal"]
}

# INICIO
@app.route("/")
def inicio():
    return render_template(
        "index.html",
        equipos=equipos
    )

# GRUPOS
@app.route("/grupos")
def grupos_page():
    return render_template(
        "grupos.html",
        grupos=grupos
    )

# TABLA
@app.route("/tabla")
def tabla():

    posiciones = [
        {
            "equipo": "Argentina",
            "pj": 3,
            "pg": 3,
            "pe": 0,
            "pp": 0,
            "gf": 8,
            "gc": 1,
            "pts": 9
        },
        {
            "equipo": "México",
            "pj": 3,
            "pg": 2,
            "pe": 1,
            "pp": 0,
            "gf": 6,
            "gc": 2,
            "pts": 7
        },
        {
            "equipo": "Brasil",
            "pj": 3,
            "pg": 2,
            "pe": 0,
            "pp": 1,
            "gf": 7,
            "gc": 3,
            "pts": 6
        }
    ]

    return render_template(
        "tabla.html",
        posiciones=posiciones
    )

# PREDICCION
@app.route("/prediccion")
def prediccion():

    resultado = {
        "local": "México",
        "visitante": "Argentina",
        "goles_local": 1,
        "goles_visitante": 2,
        "ganador": "Argentina"
    }

    return render_template(
        "prediccion.html",
        resultado=resultado
    )

# ELIMINATORIAS
@app.route("/eliminatorias")
def eliminatorias():

    octavos = [
        ("México", "Uruguay"),
        ("Argentina", "Chile"),
        ("Brasil", "Portugal"),
        ("Francia", "España")
    ]

    return render_template(
        "eliminatorias.html",
        octavos=octavos
    )

# CAMPEON
@app.route("/campeon")
def campeon():

    return render_template(
        "campeon.html",
        campeon="Argentina"
    )

# PARTIDOS API
@app.route("/partidos")
def partidos():

    lista_partidos = [
        {
            "fecha": "11/06/2026",
            "local": "México",
            "visitante": "Canadá",
            "goles_local": 2,
            "goles_visitante": 1
        },
        {
            "fecha": "12/06/2026",
            "local": "Argentina",
            "visitante": "Uruguay",
            "goles_local": 3,
            "goles_visitante": 1
        },
        {
            "fecha": "13/06/2026",
            "local": "Brasil",
            "visitante": "Colombia",
            "goles_local": 2,
            "goles_visitante": 0
        },
        {
            "fecha": "14/06/2026",
            "local": "Francia",
            "visitante": "Alemania",
            "goles_local": 1,
            "goles_visitante": 1
        },
        {
            "fecha": "15/06/2026",
            "local": "España",
            "visitante": "Portugal",
            "goles_local": 2,
            "goles_visitante": 1
        }
    ]

    return render_template(
        "partidos.html",
        partidos=lista_partidos
    )

# ESTADISTICAS
@app.route("/estadisticas")
def estadisticas():

    datos = [
        {
            "equipo": "Argentina",
            "goles": 8,
            "victorias": 3,
            "derrotas": 0
        },
        {
            "equipo": "México",
            "goles": 6,
            "victorias": 2,
            "derrotas": 0
        },
        {
            "equipo": "Brasil",
            "goles": 7,
            "victorias": 2,
            "derrotas": 1
        },
        {
            "equipo": "Francia",
            "goles": 5,
            "victorias": 2,
            "derrotas": 1
        }
    ]

    return render_template(
        "estadisticas.html",
        datos=datos
    )

if __name__ == "__main__":
    app.run(debug=True)