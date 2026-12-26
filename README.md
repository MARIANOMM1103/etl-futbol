# ⚽ Pipeline ETL de la Premier League

Pipeline ETL automatizado que extrae a diario los equipos, jugadores y partidos de la Premier League desde la API de football-data.org, los transforma con Python y los carga en una base PostgreSQL en la nube.

**Resultado destacado:** reduje el tiempo de carga de 83.5 a 3.9 segundos al cambiar inserciones fila por fila por inserciones en lote.

## Cómo funciona

```mermaid
flowchart LR
    A[API football-data.org] --> B[extraer.py]
    B --> C[(JSON crudo)]
    C --> D[transformar.py]
    D --> E[cargar.py]
    E --> F[(PostgreSQL en Neon)]
    G[GitHub Actions, cada día] -.-> B
```

## Tecnologías

| Uso | Herramienta |
|---|---|
| Lenguaje | Python 3.15 |
| Consumo de la API | requests |
| Base de datos | PostgreSQL, alojado en Neon |
| Conexión con la base | psycopg |
| Automatización | GitHub Actions |
| Control de versiones | Git y GitHub |

## Modelo de datos

- **equipos:** datos generales de cada club.
- **jugadores:** cada jugador pertenece a un equipo.
- **partidos:** cada partido se relaciona con dos equipos, local y visitante.

## Decisiones de diseño

- **Upsert (`ON CONFLICT`):** ejecutar el pipeline varias veces no duplica datos.
- **Una sola transacción:** se guarda todo o nada.
- **Carga en lote:** reduce los viajes de red hacia la nube.
- **Pocas peticiones:** la API gratuita permite 10 por minuto y el pipeline usa solo 2 por ejecución.
- **Credenciales fuera del código:** `.env` en local y GitHub Secrets en la nube.

## Calidad de datos

Los conteos de filas eran correctos, pero una consulta mostró 165 partidos terminados y solo 160 con marcador. El upsert no actualizaba las columnas de goles; al corregirlo, quedaron 165 de 165.

## Cómo ejecutarlo

1. Clona el repositorio e instala las dependencias: `pip install -r requirements.txt`
2. Crea las tablas en PostgreSQL con `crear_tablas.sql`.
3. Copia `.env.example` como `.env` y llena tus credenciales.
4. Ejecuta `python main.py`.
