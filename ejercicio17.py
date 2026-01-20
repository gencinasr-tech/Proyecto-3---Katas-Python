# Crea una función que tome una lista de dígitos y devuelva el número correspondiente. Por ejemplo, [5,7,2] corresponde al número 572. Usa la función reduce().

def funcion(lista_numeros):

    # no me funcionaba la funcion reduce... y pregunté a la ia por q y era por q hay q importarla de una biblioteca

    from functools import reduce 

    b= reduce(lambda acc,val: acc*10 +val, lista_numeros)

    return b

print(funcion((1,2,3,4,5,6)))