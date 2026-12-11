import liga

from liga import cargar, goles_por_fecha


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_calcula_estadisticas_de_partidos_jugados():
    base = cargar()
    tabla = liga.posiciones(base)

    assert ("boca-unidos", 2, 1, 1, 0, 4, 1, 3, 4) in tabla


def test_ca2_ignora_partidos_pendientes_y_muestra_sus_equipos(tmp_path):
    ruta = tmp_path / "partidos.csv"
    ruta.write_text(
        "fecha,local,visitante,goles_local,goles_visitante\n1,gamma,delta,,\n",
        encoding="utf-8",
    )
    base = cargar(ruta)
    tabla = liga.posiciones(base)

    assert tabla == [
        ("delta", 0, 0, 0, 0, 0, 0, 0, 0),
        ("gamma", 0, 0, 0, 0, 0, 0, 0, 0),
    ]


def test_ca3_ordena_por_puntos_diferencia_goles_goles_favor_y_nombre(tmp_path):
    ruta = tmp_path / "partidos.csv"
    ruta.write_text(
        "fecha,local,visitante,goles_local,goles_visitante\n"
        "1,zeta,rival1,2,1\n"
        "1,beta,rival2,2,1\n"
        "1,alfa,rival3,1,0\n"
        "1,zona,rival4,1,0\n"
        "1,omega,final,0,0\n"
        "2,zona,rival6,0,5\n"
        "1,rival5,otro,1,0\n"
        "2,omega,final,0,0\n",
        encoding="utf-8",
    )
    base = cargar(ruta)
    tabla = liga.posiciones(base)

    assert tabla == [
        ("rival6", 1, 1, 0, 0, 5, 0, 5, 3),
        ("beta", 1, 1, 0, 0, 2, 1, 1, 3),
        ("zeta", 1, 1, 0, 0, 2, 1, 1, 3),
        ("alfa", 1, 1, 0, 0, 1, 0, 1, 3),
        ("rival5", 1, 1, 0, 0, 1, 0, 1, 3),
        ("zona", 2, 1, 0, 1, 1, 5, -4, 3),
        ("final", 2, 0, 2, 0, 0, 0, 0, 2),
        ("omega", 2, 0, 2, 0, 0, 0, 0, 2),
        ("rival1", 1, 0, 0, 1, 1, 2, -1, 0),
        ("rival2", 1, 0, 0, 1, 1, 2, -1, 0),
        ("otro", 1, 0, 0, 1, 0, 1, -1, 0),
        ("rival3", 1, 0, 0, 1, 0, 1, -1, 0),
        ("rival4", 1, 0, 0, 1, 0, 1, -1, 0),
    ]


def test_ca4_formatea_encabezado_y_una_fila_por_equipo():
    filas = [("alfa", 1, 1, 0, 0, 2, 0, 2, 3)]
    salida = liga.formatear_posiciones(filas)

    assert salida == (
        "Equipo, PJ, PG, PE, PP, GF, GC, DG, Pts\n"
        "alfa, 1, 1, 0, 0, 2, 0, 2, 3"
    )
