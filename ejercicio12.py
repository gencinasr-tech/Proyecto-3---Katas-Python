# Genera una función que, al recibir una frase, devuelva una lista con la longitud de cada palabra. Usa la función map()
def calcular_longiud (frase):


    return list(map(len, frase.split()))

print(calcular_longiud("hola mundo"))