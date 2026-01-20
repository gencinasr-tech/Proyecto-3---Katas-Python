# Crea una función llamada procesar_texto
# Procesa un texto según la opción especificada: contar_palabras, reemplazar_palabras o eliminar_palabra.

# 1. Función para contar palabras (separada)
def contar_palabras(texto):
    palabras = texto.split()
    conteo = {}
    for p in palabras:
        if p in conteo:
            conteo[p] += 1
        else:
            conteo[p] = 1
    return conteo

# 2. Función para reemplazar palabras
def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    return texto.replace(palabra_original, palabra_nueva)

# 3. Función para eliminar palabras 
def eliminar_palabra(texto, palabra):
    return texto.replace(palabra, "")

# 4. Función principal que coordina todo
def procesar_texto(texto, opcion, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    
    elif opcion == "reemplazar":
        # args[0] es la palabra vieja, args[1] es la nueva
        return reemplazar_palabras(texto, args[0], args[1])
    
    elif opcion == "eliminar":
        # args[0] es la palabra a eliminar
        return eliminar_palabra(texto, args[0])
    
    else:
        return "Opción no válida"

# VERIFICACIÓN

texto_ejemplo = "hola mundo hola python mundo"

# Prueba 1: Contar
print("--- Contar ---")
print(procesar_texto(texto_ejemplo, "contar"))

# Prueba 2: Reemplazar
print("\n--- Reemplazar ---")
print(procesar_texto(texto_ejemplo, "reemplazar", "mundo", "universo"))

# Prueba 3: Eliminar 
print("\n--- Eliminar ---")
print(procesar_texto(texto_ejemplo, "eliminar", "python"))