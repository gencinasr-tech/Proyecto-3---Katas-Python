# Escribe un programa que determine qué calificación en texto tiene un alumno según su calificación numérica.
# Reglas:
#         0 - 69: insuficiente
#         70 - 79: bien
#         80 - 89: muy bien
#         90 - 100: excelente

def nota_alumno(nota):

    if nota >= 0 and nota <= 69:
        return "INSUFICIENTE"
    elif nota >= 70 and nota <= 79:
        return "BIEN"
    elif nota >= 80 and nota <= 89:
        return "MUY BIEN"
    elif nota >= 90 and nota <= 100:
        return "EXCELENTE"
    else:
        return "Nota fuera de rango"


mi_nota = int(input("Indica una nota del 0 al 100: "))

resultado = nota_alumno(mi_nota)

print("Tu calificación es:", resultado)