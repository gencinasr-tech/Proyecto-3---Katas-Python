# Genera una función que calcule la diferencia entre los valores de dos listas. Usa la función map().

listax= [1,2,3,4,5]
listay= [6,7,8,9,11]

print(list(map(lambda x,y : x-y, listax,listay)))