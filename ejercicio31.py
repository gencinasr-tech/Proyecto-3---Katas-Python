# Crea una función que solicite al usuario ingresar una lista de nombres y luego un nombre para buscar en esa lista. Si el nombre está en la lista, imprime un mensaje indicando que fue encontrado; de lo contrario, lanza una excepción.

def funcion():

    lista = ["Ana", "Pepe", "Luis"]

    hola = input("Dime un nombre")

    if hola in lista:
        print("Encontrado")
    else: raise ValueError("Nombre no encontrado")

funcion()

