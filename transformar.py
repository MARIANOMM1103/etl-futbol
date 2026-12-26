import json

def leer(nombre_archivo):
    with open("datos/" + nombre_archivo, "r", encoding="utf-8") as archivo:
        return json.load(archivo)

def transformar_equipos(datos):
    filas = []
    for equipo in datos["teams"]:
        fila = {
            "id": equipo["id"],
            "nombre": equipo["name"],
            "nombre_corto": equipo["shortName"],
            "tla": equipo["tla"],
            "anio_fundacion": equipo["founded"],
            "estadio": equipo["venue"],
            "escudo": equipo["crest"],
        }
        filas.append(fila)
    return filas

def transformar_jugadores(datos):
    filas = []
    for equipo in datos["teams"]:
        for jugador in equipo["squad"]:
            fila = {
                "id": jugador["id"],
                "id_equipo": equipo["id"],
                "nombre": jugador["name"],
                "posicion": jugador["position"],
                "fecha_nacimiento": jugador["dateOfBirth"],
                "nacionalidad": jugador["nationality"],
            }
            filas.append(fila)
    return filas

def transformar_partidos(datos):
    filas = []
    for partido in datos["matches"]:
        fila = {
            "id": partido["id"],
            "fecha_utc": partido["utcDate"],
            "estado": partido["status"],
            "jornada": partido["matchday"],
            "id_equipo_local": partido["homeTeam"]["id"],
            "id_equipo_visitante": partido["awayTeam"]["id"],
            "ganador": partido["score"]["winner"],
            "duracion": partido["score"]["duration"],
            "goles_local_ft": partido["score"]["fullTime"]["home"],
            "goles_visitante_ft": partido["score"]["fullTime"]["away"],
            "goles_local_ht": partido["score"]["halfTime"]["home"],
            "goles_visitante_ht": partido["score"]["halfTime"]["away"],
            "ultima_actualizacion": partido["lastUpdated"],
        }
        filas.append(fila)
    return filas

def revisar(nombre, filas, obligatorias):
    ids = [fila["id"] for fila in filas]
    repetidos = len(ids) - len(set(ids))

    vacios = 0
    for fila in filas:
        for columna in obligatorias:
            if fila[columna] is None:
                vacios = vacios + 1

    print(nombre, "| filas:", len(filas), "| repetidos:", repetidos, "| vacíos:", vacios)


def ejecutar_transformacion():
    equipos = transformar_equipos(leer("equipos.json"))
    revisar("equipos", equipos, ["id", "nombre"])

    jugadores = transformar_jugadores(leer("equipos.json"))
    revisar("jugadores", jugadores, ["id", "id_equipo", "nombre"])

    partidos = transformar_partidos(leer("partidos.json"))
    revisar("partidos", partidos, ["id", "fecha_utc", "estado", "jornada", "id_equipo_local", "id_equipo_visitante"])

    return equipos, jugadores, partidos

if __name__ == "__main__":
    ejecutar_transformacion()
    