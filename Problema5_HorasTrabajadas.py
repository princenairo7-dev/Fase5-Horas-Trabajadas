# ============================================================
#  Universidad Nacional Abierta y a Distancia - UNAD
#  Nairobys Rocha Mora
#  Curso: Fundamentos de Programacion (213022)
#  Fase 5 - Evaluacion Final POA
#  Problema 5: Calculo de horas trabajadas semanales
# ------------------------------------------------------------
#  Descripcion:
#  El programa registra las horas trabajadas por un equipo
#  durante la semana (lunes a viernes), calcula el total de
#  horas por persona y clasifica la jornada como "Sobretiempo"
#  o "Horario Estandar" segun un umbral de 40 horas.
# ============================================================


# Constante: umbral de horas estandar a la semana
UMBRAL_HORAS = 40


def calcular_total_horas(dias):
    """
    Calcula la suma total de horas trabajadas en la semana.

    Parametro:
        dias -> lista con las horas de lunes a viernes.
    Retorna:
        La suma de todas las horas de la semana.
    """
    total = 0
    # Estructura de repeticion: recorre cada dia y acumula las horas
    for horas in dias:
        total = total + horas
    return total


def clasificar_jornada(total_horas):
    """
    Clasifica la jornada laboral segun el total de horas.

    Parametro:
        total_horas -> total de horas trabajadas en la semana.
    Retorna:
        'Sobretiempo' si supera el umbral de 40 horas,
        'Horario Estandar' en caso contrario.
    """
    # Estructura de control: decide la clasificacion
    if total_horas > UMBRAL_HORAS:
        return "Sobretiempo"
    else:
        return "Horario Estandar"


def mostrar_informe(matriz):
    """
    Recorre la matriz de recursos e imprime el informe final
    con el nombre, total de horas y clasificacion de cada uno.

    Parametro:
        matriz -> lista de listas con los datos de cada recurso.
    """
    print("=" * 55)
    print("        INFORME DE HORAS TRABAJADAS - SEMANA")
    print("=" * 55)

    # Estructura de repeticion: recorre cada fila (recurso) de la matriz
    for fila in matriz:
        nombre = fila[0]
        # Las horas estan en las posiciones 1 a 5 (lunes a viernes)
        dias = fila[1:6]

        # Se llama a las funciones para procesar los datos
        total = calcular_total_horas(dias)
        clasificacion = clasificar_jornada(total)

        # Salida de datos por cada recurso
        print("Recurso:         ", nombre)
        print("Total de horas:  ", total)
        print("Clasificacion:   ", clasificacion)
        print("-" * 55)


# ============================================================
#  DATOS INICIALES - Matriz con 4 recursos
#  Formato de cada fila:
#  [Nombre, Lunes, Martes, Miercoles, Jueves, Viernes]
# ============================================================
horas_equipo = [
    ["Ana Gomez",     8,  9,  8, 10,  9],
    ["Carlos Ruiz",   7,  8,  8,  7,  8],
    ["Diana Perez",   9, 10,  9, 10, 10],
    ["Esteban Mora",  8,  8,  8,  8,  8]
]


# ============================================================
#  PROGRAMA PRINCIPAL
# ============================================================
mostrar_informe(horas_equipo)