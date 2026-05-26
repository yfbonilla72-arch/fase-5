# YENNY FERNANDA BONILLA
#  1110532067
# CURSO_FUNDAMENTOS DE PROGRAMACION
# GRUPO: 579

# Matriz:
# [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

recursos = [
    ["Ana", 8, 8, 9, 8, 9],
    ["Sofia", 7, 8, 8, 8, 8],
    ["Laura", 9, 9, 8, 9, 9],
    ["Damian", 8, 7, 8, 7, 8]
]


# Función para calcular la clasificación
def calcular_jornada(total_horas):

    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario Estándar"


# Título de salida
print("\nREPORTE DE HORAS SEMANALES")
print("=" * 40)

# Recorrer la matriz
for recurso in recursos:

    # Guardar nombre
    nombre = recurso[0]

    # Sumar horas desde lunes hasta viernes
    total_horas = sum(recurso[1:])

    # Llamar función
    clasificacion = calcular_jornada(total_horas)

    # Mostrar resultados
    print("Nombre:", nombre)
    print("Total de horas:", total_horas)
    print("Clasificación:", clasificacion)
    print("-" * 40)

print("Proceso finalizado.")