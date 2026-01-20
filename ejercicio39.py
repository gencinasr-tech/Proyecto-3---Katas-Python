# Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo", "circulo" o "triangulo") y datos (una tupla con los datos necesarios para calcular el área de la figura).

def area(figura, datos):
    if figura == "rectangulo":
        base, altura = datos
        area = base * altura
        return area
    elif figura == "triangulo":
        base, altura = datos
        area = (base * altura) / 2

        return area
    elif figura == "circulo":
        dato = datos[0]
        area = 3.1416 * dato**2

        return round(area, 4 )


# VERIFICACIÓN 
print("--- Rectangulo ---")
print(area("rectangulo",(4,5)))
print("--- triangulo ---")
print(area("triangulo",(4,5)))
print("--- circulo ---")
print(area("circulo",(4,)))


