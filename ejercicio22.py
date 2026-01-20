# Dada una lista numérica, obtén el producto total de los valores. Usa la función reduce().

from functools import reduce 

lista=[1,2,3,4]
acc = 1
resultado = reduce(lambda acc, val: acc*val,lista )

print(resultado)