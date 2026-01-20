# Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map().

def comversion(lista_tuplas):
    
# Se me complico lo de tupla y luego entender q .join se puede poner un un espacio

    return list(map(lambda tupla: " ".join(tupla), lista_tuplas))

print(comversion((("Hola", "Mundo",), ("Python", "Mola"), ("Aprender", "Codigo", "es", "complicado"))))
