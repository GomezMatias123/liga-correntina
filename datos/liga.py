import csv
import sqlite3
from pathlib import Path

RAIZ = Path(__file__).parent
ENCABEZADO_POSICIONES = "Equipo, PJ, PG, PE, PP, GF, GC, DG, Pts"
SEPARADOR_COLUMNAS = ", "
SALTO_LINEA = "\n"


def cargar(ruta_csv=RAIZ / "data" / "partidos.csv"):
    """Carga el CSV en una base SQLite en memoria."""
    base = sqlite3.connect(":memory:")
    base.execute(
        "CREATE TABLE partidos (fecha INTEGER, local TEXT, visitante TEXT,"
        " goles_local INTEGER, goles_visitante INTEGER)"
    )
    with open(ruta_csv, encoding="utf-8", newline="") as archivo:
        filas = [
            (
                int(f["fecha"]),
                f["local"],
                f["visitante"],
                int(f["goles_local"]) if f["goles_local"] else None,
                int(f["goles_visitante"]) if f["goles_visitante"] else None,
            )
            for f in csv.DictReader(archivo)
        ]
    base.executemany("INSERT INTO partidos VALUES (?, ?, ?, ?, ?)", filas)
    return base


def consultar(base, nombre):
    """Ejecuta sql/<nombre>.sql y devuelve las filas."""
    sql = (RAIZ / "sql" / f"{nombre}.sql").read_text(encoding="utf-8")
    return base.execute(sql).fetchall()


def goles_por_fecha(base):
    return consultar(base, "goles_por_fecha")


def posiciones(base: sqlite3.Connection) -> list[tuple[str, int, int, int, int, int, int, int, int]]:
    """Devuelve las posiciones ordenadas del torneo."""
    return consultar(base, "posiciones")


def formatear_posiciones(
    filas: list[tuple[str, int, int, int, int, int, int, int, int]],
) -> str:
    """Formatea el encabezado y las filas de la tabla."""
    filas_formateadas = [SEPARADOR_COLUMNAS.join(map(str, fila)) for fila in filas]
    return SALTO_LINEA.join([ENCABEZADO_POSICIONES, *filas_formateadas])


if __name__ == "__main__":
    base = cargar()
    for fecha, goles in goles_por_fecha(base):
        print(f"Fecha {fecha}: {goles} goles")
    print(formatear_posiciones(posiciones(base)))
