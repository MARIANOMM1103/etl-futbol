import json
import os
import requests
from dotenv import load_dotenv

load_dotenv()
token = os.getenv("API_TOKEN")

headers = {"X-Auth-Token": token}
URL_BASE = "https://api.football-data.org/v4/competitions/PL/"

def extraer(recurso):
    respuesta = requests.get(URL_BASE + recurso, headers=headers, timeout=30)
    respuesta.raise_for_status()
    return respuesta.json()

def guardar(datos, nombre_archivo):
    os.makedirs("datos", exist_ok=True)
    with open("datos/" + nombre_archivo, "w", encoding="utf-8") as archivo:
        json.dump( datos,archivo, ensure_ascii=False, indent=2)

def ejecutar_extraccion():
    datos_equipos = extraer("teams")
    datos_partidos = extraer("matches")
    
    print("Equipos:", len(datos_equipos["teams"]))
    print("Partidos:", len(datos_partidos["matches"]))

    guardar(datos_equipos, "equipos.json")
    guardar(datos_partidos, "partidos.json")
    
if __name__ == "__main__":
    ejecutar_extraccion()
    
