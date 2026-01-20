# Crea una función que calcule el cubo de un número dado mediante una función lambda.

def funcion(numero):

    # yo siempre hacia algo parecido a esto resultado = list(map(lambda x: x ** 3, lista_numeros)) y cuando ponia , numero en esto no funcionaba asi q probe otras cosas y esto de ponerlo (numero), funcionaba asiq lo he dejado asi.

    return (lambda x: x ** 3)(numero)

print(funcion(2))
