# Genera una función que, para un conjunto de caracteres, devuelva una lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no pueden estar repetidas. Usa la función map().

def mayus_minus(caracteres):

    lista_chars = list(set(caracteres))
    return list(map(lambda x: (x.upper(), x.lower()), lista_chars))

print(mayus_minus("abcd"))