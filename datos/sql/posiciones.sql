WITH equipos AS (
SELECT local AS equipo FROM partidos
UNION
SELECT visitante AS equipo FROM partidos
)
SELECT equipos.equipo AS equipo, COUNT(partidos.fecha) AS pj,
SUM(CASE WHEN (equipos.equipo = partidos.local AND goles_local > goles_visitante)
OR (equipos.equipo = partidos.visitante AND goles_visitante > goles_local) THEN 1 ELSE 0 END) AS pg,
SUM(CASE WHEN goles_local = goles_visitante THEN 1 ELSE 0 END) AS pe,
SUM(CASE WHEN (equipos.equipo = partidos.local AND goles_local < goles_visitante)
OR (equipos.equipo = partidos.visitante AND goles_visitante < goles_local) THEN 1 ELSE 0 END) AS pp,
COALESCE(SUM(CASE WHEN equipos.equipo = partidos.local THEN goles_local
ELSE goles_visitante END), 0) AS gf,
COALESCE(SUM(CASE WHEN equipos.equipo = partidos.local THEN goles_visitante
ELSE goles_local END), 0) AS gc,
COALESCE(SUM(CASE WHEN equipos.equipo = partidos.local
THEN goles_local - goles_visitante ELSE goles_visitante - goles_local END), 0) AS dg,
SUM(CASE WHEN (equipos.equipo = partidos.local AND goles_local > goles_visitante)
OR (equipos.equipo = partidos.visitante AND goles_visitante > goles_local) THEN 3
WHEN goles_local = goles_visitante THEN 1 ELSE 0 END) AS puntos
FROM equipos
LEFT JOIN partidos
ON (equipos.equipo = partidos.local OR equipos.equipo = partidos.visitante) AND goles_local IS NOT NULL AND goles_visitante IS NOT NULL
GROUP BY equipos.equipo
ORDER BY puntos DESC, dg DESC, gf DESC, equipo ASC;
