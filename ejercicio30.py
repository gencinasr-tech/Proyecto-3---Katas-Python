# Crea una función que determine si dos palabras son anagramas, es decir, si están formadas por las mismas letras pero en diferente orden.

def anagrama(p1,p2):

    # Esto es para que ponga las letras en orden alfabetico
    p1 = sorted(p1)
    p2= sorted(p2)

    if p1 == p2:
        return("True")
    else: return ("False")

print(anagrama("amor","hola"))
print(anagrama("amor","ramo"))
