import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

sql_equipos = """
    INSERT INTO equipos (id, nombre, nombre_corto, tla, anio_fundacion, estadio, escudo)
    VALUES (%(id)s, %(nombre)s, %(nombre_corto)s, %(tla)s, %(anio_fundacion)s, %(estadio)s, %(escudo)s)
        ON CONFLICT (id) DO UPDATE SET
        nombre = EXCLUDED.nombre,
        nombre_corto = EXCLUDED.nombre_corto,
        tla = EXCLUDED.tla,
        anio_fundacion = EXCLUDED.anio_fundacion,
        estadio = EXCLUDED.estadio,
        escudo = EXCLUDED.escudo
"""
sql_jugadores = """
    INSERT INTO jugadores (id, id_equipo, nombre, posicion, fecha_nacimiento, nacionalidad)
    VALUES (%(id)s, %(id_equipo)s, %(nombre)s, %(posicion)s, %(fecha_nacimiento)s, %(nacionalidad)s)
    ON CONFLICT (id) DO UPDATE SET
        id_equipo = EXCLUDED.id_equipo,
        nombre = EXCLUDED.nombre,
        posicion = EXCLUDED.posicion,
        fecha_nacimiento = EXCLUDED.fecha_nacimiento,
        nacionalidad = EXCLUDED.nacionalidad
"""
sql_partidos = """
    INSERT INTO partidos (
        id, fecha_utc, estado, jornada,
        id_equipo_local, id_equipo_visitante,
        ganador, duracion,
        goles_local_ft, goles_visitante_ft,
        goles_local_ht, goles_visitante_ht,
        ultima_actualizacion
    )
    VALUES (
        %(id)s, %(fecha_utc)s, %(estado)s, %(jornada)s,
        %(id_equipo_local)s, %(id_equipo_visitante)s,
        %(ganador)s, %(duracion)s,
        %(goles_local_ft)s, %(goles_visitante_ft)s,
        %(goles_local_ht)s, %(goles_visitante_ht)s,
        %(ultima_actualizacion)s
    )
    ON CONFLICT (id) DO UPDATE SET
        fecha_utc = EXCLUDED.fecha_utc,
        estado = EXCLUDED.estado,
        jornada = EXCLUDED.jornada,
        id_equipo_local = EXCLUDED.id_equipo_local,
        id_equipo_visitante = EXCLUDED.id_equipo_visitante,
        ganador = EXCLUDED.ganador,
        duracion = EXCLUDED.duracion,
        goles_local_ft = EXCLUDED.goles_local_ft,
        goles_visitante_ft = EXCLUDED.goles_visitante_ft,
        goles_local_ht = EXCLUDED.goles_local_ht,
        goles_visitante_ht = EXCLUDED.goles_visitante_ht,
        ultima_actualizacion = EXCLUDED.ultima_actualizacion
"""
def ejecutar_carga(equipos, jugadores, partidos):
    conexion = psycopg.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
    
    )
    

    cursor = conexion.cursor()
    cursor.executemany(sql_equipos, equipos)
    cursor.executemany(sql_jugadores, jugadores)
    cursor.executemany(sql_partidos, partidos)

    conexion.commit()

    resultado = conexion.execute("SELECT COUNT(*) FROM equipos")
    print(resultado.fetchone())

    resultado = conexion.execute("SELECT COUNT(*) FROM jugadores")
    print(resultado.fetchone())

    resultado = conexion.execute("SELECT COUNT(*) FROM partidos")
    print(resultado.fetchone())

    conexion.close()

if __name__== "__main__":
 from transformar import ejecutar_transformacion
 equipos, jugadores, partidos = ejecutar_transformacion()
 ejecutar_carga(equipos, jugadores, partidos)