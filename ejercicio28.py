# Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.


def buscar(lista):

    vaul= []
# He realizado un sencillo bucle parameter cada palabra en el vaul y si ya estaba ps devuelve la palabra repetida si no estaba lo mete dentro del vaul
    for repe in lista:
        if repe in vaul:
            return repe
 # El breack para cuando lo entuentre que pare la funcion. Para q sea el 1 elemento duplicado solo
            break
        else:   vaul.append(repe)

print(buscar([1,22,22,3]))
