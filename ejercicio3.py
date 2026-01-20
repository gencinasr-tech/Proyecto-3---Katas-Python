# Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros. La función debe devolver una lista con todas las palabras de la lista original que contengan la palabra objetivo.

lista = ["amigo", "hermano", "primo", "gorra", "agora", "ramo"]

def buscador(lista, objetivo):
   busqueda = []
   for palabra in lista:
      if objetivo in palabra:
         busqueda.append(palabra)

   return busqueda

print (buscador(lista, "mo"))
    
