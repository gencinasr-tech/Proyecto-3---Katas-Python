# Escribe una función que reciba una lista de números y calcule su promedio. Si la lista está vacía, lanza una excepción personalizada y maneja el error adecuadamente.

def media(numeros):
    try:
        if len(numeros) == 0:
            raise ValueError("La lista no puede estar vacía")

        return sum(numeros) / len(numeros)

    except ValueError :
        return  ValueError("La lista no puede estar vacía")

    except TypeError:
        return "Error: No puedes poner palabras, tienen que ser números."

# PRUEBAS
print("Prueba 1:", media([1]))      
print("Prueba 2:", media("hola"))   
print("Prueba 3:", media([10, 20])) 
print("Prueba 4:", media([]))