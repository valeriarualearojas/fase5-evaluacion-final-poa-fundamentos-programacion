
# PROBLEMA 1: Evaluación del nivel de compromiso de sesiones

# 1. Datos: Matriz de sesiones de clientes
# Formato: [ID del Cliente, Duración en segundos, Número de clics]

sesiones = [
    [101, 240, 12],
    [102, 45, 2],
    [103, 120, 6],
    [104, 200, 5],
    [105, 90, 10],
    [106, 300, 15],
    [107, 30, 1],
    [108, 150, 8],
    [109, 210, 10],
    [110, 75, 2]
]


def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


print("==========================================")
print("     INFORME DE COMPROMISO DE SESIONES")
print("==========================================")
print("ID del Cliente\tClasificación")
print("------------------------------------------")

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print(f"{id_cliente}\t\t{clasificacion}")

print("==========================================")
