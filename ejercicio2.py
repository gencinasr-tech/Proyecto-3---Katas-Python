# Dada una lista de números, obtén una nueva lista con el doble de cada valor. Usa la función map().


lista_numeros = [1, 2, 3, 4, 6]

# Entiendo lambda y map pero casi siempre se me olvida q hay q poner list 

print (list(map(lambda x: x * 2, lista_numeros)))

# Yo lo haria asi aun q no se si seria lo mas correcto
# dobles = [x * 2 for x in lista_numeros]
# print (dobles)