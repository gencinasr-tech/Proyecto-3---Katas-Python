# Crea una función que retorne las palabras de una lista que comiencen con una letra en específico. Usa la función filter().

def filtrar_por_letra(lista_palabras, letra):

    # Lo que he puesto es q da igual q sea mayusculo o miniscula, q me suelo confuncir bastante...

    return list(filter(lambda x: x.lower().startswith(letra.lower()), lista_palabras))

print(filtrar_por_letra(["Arbol", "Barco", "Avion", "Casa"], "A"))