# PROBLEMA 5 - FASE 5
# Calculo de horas trabajadas y clasificacion
# de jornada laboral

# Matriz de trabajadores
# Nombre, Lunes, Martes, Miercoles, Jueves, Viernes

trabajadores = [
    ["Carlos", 9, 8, 9, 8, 8],
    ["Maria", 8, 8, 8, 8, 8],
    ["Andres", 10, 9, 8, 9, 8],
    ["Laura", 7, 8, 8, 7, 8]
]


# Funcion para calcular las horas semanales y clasificar la jornada laboral

def calcular_jornada(trabajador):

    total_horas = 0

    for i in range(1, 6):
        total_horas = total_horas + trabajador[i]

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion


# Mostrar los resultados

print("REPORTE DE HORAS TRABAJADAS")
print("----------------------------------------")

for trabajador in trabajadores:

    total, clasificacion = calcular_jornada(trabajador)

    print("Nombre del trabajador:", trabajador[0])
    print("Total de horas semanales:", total)
    print("Clasificacion de la jornada:", clasificacion)
    print("----------------------------------------")