# Escribe una función que tome una cadena de texto y un número entero n como parámetros y devuelva una lista de todas las palabras que sean más largas que n. Usa la función filter().

def funcion(lista_palabras,m):

    a= list(filter(lambda x: len(x) >m, lista_palabras))
    return a

print(funcion(("perro", "gato", "elefante", "sol"),4))