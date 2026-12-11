# Plan: Tabla de posiciones

**Módulo:** datos
**Spec:** `spec.md`

## Archivo de código

- `datos/liga.py` (función de consulta y salida de consola).
- `datos/sql/posiciones.sql` (consulta de posiciones, requerida por la arquitectura del módulo).

## Enfoque
- Calcular estadísticas agrupadas por equipo a partir de partidos jugados.
- Incluir los equipos de partidos pendientes sin contar esos encuentros.
- Aplicar puntaje y desempates en SQL y exponerlos mediante `posiciones(base)`.
- Conservar el resumen actual y mostrar la tabla desde el bloque `if __name__ == "__main__"` del script existente.

## Estándares que aplican
- Una consulta por archivo SQL, columnas explícitas, alias `AS`, palabras clave en mayúscula y máximo 25 líneas.
- Python con type hints, nombres `snake_case` y `pathlib.Path`; respetar límites de líneas.
- Un test por criterio, con ID `CA-N`; E2E marcado `@pytest.mark.e2e`.

## Riesgos y casos borde
- Los goles `NULL` de partidos pendientes deben excluirse de resultados y estadísticas.
- Un equipo que solo aparece en partidos pendientes debe quedar con estadísticas en cero.
