# Calcula la diferencia total en los valores de una lista. Usa la función reduce().

from functools import reduce 

numeros = [50, 10, 5, 222]

resta = reduce(lambda acc,val: acc-val, numeros)

print(resta)