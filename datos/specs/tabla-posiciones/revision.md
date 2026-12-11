# Revisión: Tabla de posiciones

**Alcance:** tarea implementada, revisada contra la spec y los estándares generales y de `datos`.
**Estado:** revisión final con el agente `revisor`.

## Resultado

- **CA-1:** puntaje y estadísticas de partidos jugados cubiertos por el test unitario.
- **CA-2:** partidos pendientes excluidos; equipos sin resultados incluidos con ceros.
- **CA-3:** orden aplicado por puntos, DG, GF y nombre; el test cubre esos desempates.
- **CA-4:** el formateador genera el encabezado y las filas; el bloque `__main__` conserva el resumen y añade la tabla. La persona confirmó la prueba manual y el E2E verifica la salida completa.

## Estándares

- Identificadores nuevos en `snake_case`; funciones nuevas con type hints y docstring.
- SQL con columnas explícitas, alias `AS`, palabras clave en mayúsculas y 25 líneas; sin `SELECT *`.
- Los `print` quedan dentro de `if __name__ == "__main__"`.
- Se agregaron tests para CA-1 a CA-4 y un E2E para HU-1; las aserciones de las pruebas previas se conservaron.
- Excepción de alcance: se usan `liga.py` y `sql/posiciones.sql` porque la consigna del módulo requiere ambos y su arquitectura mantiene el SQL en `sql/`. Esto excede el límite general de un archivo de código por tarea.

## Verificación

`python -m pytest -m "not e2e"`: 5 pasaron, 1 E2E fue excluido.
`python -m pytest -m e2e`: 2 pasaron, 5 tests fueron excluidos.

## Revisión del agente revisor

- **HU-1:** cumplida; `test_hu1_muestra_resumen_y_tabla_de_posiciones` verifica resumen, encabezado y filas ordenadas.
- **CA-1:** cumplido por `test_ca1_calcula_estadisticas_de_partidos_jugados`.
- **CA-2:** cumplido por `test_ca2_ignora_partidos_pendientes_y_muestra_sus_equipos`.
- **CA-3:** cumplido por `test_ca3_ordena_por_puntos_diferencia_goles_goles_favor_y_nombre`.
- **CA-4:** cumplido por `test_ca4_formatea_encabezado_y_una_fila_por_equipo` y el E2E de HU-1.
- T1–T5 están marcadas completas; T3 quedó marcada antes de escribir T4.
- El caso de equipos que solo aparecen en partidos pendientes tiene test; no se detectó código agregado solo para un test ni cambios fuera del alcance.
- Desvío documentado: la consigna y arquitectura de `datos` requieren `liga.py` y `sql/posiciones.sql`, aunque el estándar general recomienda un archivo de código por tarea.
