from extraer import ejecutar_extraccion
from transformar import ejecutar_transformacion
from cargar import ejecutar_carga
import logging
import sys

logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8",
)

def main():
    logging.info("1. Extrayendo...")
    ejecutar_extraccion()

    logging.info("2. Transformando...")
    equipos, jugadores, partidos = ejecutar_transformacion()

    logging.info("3. Cargando...")
    ejecutar_carga(equipos, jugadores, partidos)

    logging.info("Pipeline terminado")

if __name__=="__main__":
    try:
        main()
    except Exception:
        logging.exception("El pipeline falló")
        sys.exit(1)
        

