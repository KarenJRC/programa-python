
# Problema 5: Matriz de horas trabajadas por un equipo durante la semana
# Estudiante: Karen Rojas

# Matriz con los nombres y las horas trabajadas
# por cada persona durante cinco días.

MATRIZ_HORAS = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 8, 8, 8],
    ["Maria", 7, 8, 8, 7, 8],
    ["Juan", 10, 9, 9, 8, 8]
]

def calcular_total_horas(fila):
    """Calcula la suma de las horas trabajadas durante la semana."""

    total = sum(fila[1:])

    return total

def clasificar_jornada(total):
    """Clasifica la jornada según el total de horas trabajadas."""

    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"

def generar_informe(matriz):
    """Muestra el total de horas y la clasificación de cada persona."""

    print("INFORME DE HORAS SEMANALES")
    print("----------------------------------")

    for fila in matriz:

        nombre = fila[0]

        total = calcular_total_horas(fila)

        jornada = clasificar_jornada(total)

        print(f"Persona: {nombre}")
        print(f"Total de horas: {total}")
        print(f"Clasificación: {jornada}")
        print("----------------------------------")

generar_informe(MATRIZ_HORAS)
