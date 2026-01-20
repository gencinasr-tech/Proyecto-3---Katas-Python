# Para una lista con elementos de tipo integer y string, obtén una nueva lista solo con los valores int. Usa la función filter().

elementos = [1, "Hola", 2, "Adiós", 5]

# Este ejercicio se me complicó por q lo hacia por otro metodo y funcionaba pero no usaba filter. Le pregunté a la ia q le faltaba a mi programa y me dijo q lo de isinstance.

print(list(filter(lambda x: isinstance(x, int), elementos)))