# Tabla de posiciones

**Módulo:** datos
**Estado:** implementada

## Problema
El módulo no permite consultar la tabla de posiciones del torneo. La persona necesita comparar el rendimiento acumulado de los equipos.

## Decisiones
- Puntaje: 3 por victoria, 1 por empate y 0 por derrota.
- Columnas: PJ, PG, PE, PP, GF, GC, DG y puntos.
- Los partidos sin jugar no suman estadísticas; sus equipos aparecen aunque todavía no tengan partidos jugados.
- Orden: puntos descendente, diferencia de gol descendente, goles a favor descendente y equipo alfabético.
- `posiciones(base)` devuelve filas ordenadas; `python liga.py` conserva el resumen actual de goles y añade la tabla.
- La salida se imprime únicamente dentro del bloque `if __name__ == "__main__"`.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | persona usuaria | consultar la tabla de posiciones | comparar el rendimiento de los equipos |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | los resultados de los partidos jugados | se calcula la tabla | cada equipo muestra PJ, PG, PE, PP, GF, GC, DG y puntos con puntaje 3/1/0 |
| CA-2 | HU-1 | partidos sin jugar | se calcula la tabla | no afectan estadísticas y sus equipos figuran con ceros si no jugaron |
| CA-3 | HU-1 | los equipos de la tabla | se ordena la tabla | quedan por puntos descendente; los empates se resuelven por DG descendente, GF descendente y nombre alfabético |
| CA-4 | HU-1 | el CSV de ejemplo | se ejecuta `python liga.py` | se conserva el resumen actual de goles y se imprime la tabla con encabezado `Equipo, PJ, PG, PE, PP, GF, GC, DG, Pts` y una fila por equipo, en el orden de CA-3 |

## Fuera de alcance
- Filtrar la tabla por fecha o torneo.
- Registrar o editar resultados.
