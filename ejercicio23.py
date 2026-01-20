# Concatena una lista de palabras. Usa la función reduce().

from functools import reduce 

palabras=["Me", " gusta ", "python"]

resultado= reduce(lambda acc, val: acc + val, palabras)

print (resultado)