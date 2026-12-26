-- EQUIPOS
CREATE TABLE equipos (
    id              INTEGER PRIMARY KEY,
    nombre          VARCHAR(100) NOT NULL,
    nombre_corto    VARCHAR(50),
    tla             VARCHAR(3),
    anio_fundacion  INTEGER,
    estadio         VARCHAR(100),
    escudo          TEXT
);

-- JUGADORES
CREATE TABLE jugadores (
    id                INTEGER PRIMARY KEY,
    id_equipo         INTEGER NOT NULL REFERENCES equipos(id),
    nombre            VARCHAR(100) NOT NULL,
    posicion          VARCHAR(30),
    fecha_nacimiento  DATE,
    nacionalidad      VARCHAR(50)
);

-- PARTIDOS
CREATE TABLE partidos (
    id                    INTEGER PRIMARY KEY,
    fecha_utc             TIMESTAMPTZ NOT NULL,
    estado                VARCHAR(20) NOT NULL,
    jornada               INTEGER NOT NULL,
    id_equipo_local       INTEGER NOT NULL REFERENCES equipos(id),
    id_equipo_visitante   INTEGER NOT NULL REFERENCES equipos(id),
    ganador               VARCHAR(20),
    duracion              VARCHAR(20),
    goles_local_ft        INTEGER,
    goles_visitante_ft    INTEGER,
    goles_local_ht        INTEGER,
    goles_visitante_ht    INTEGER,
    ultima_actualizacion  TIMESTAMPTZ
);