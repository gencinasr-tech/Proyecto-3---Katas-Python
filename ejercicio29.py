# Crea una función que convierta una variable en una cadena de texto y enmascare todos los caracteres con el carácter '#' excepto los últimos cuatro.

def targeta(tarjeta):


    longitud = len(tarjeta) 
    # Esto coje los ultimos 4 digitos 
    ultimos4= tarjeta[-4:]
    # Lo multiplico por "#" por q da "#" de nuevo 
    asd= "#" * (longitud - 4)
    return( asd + ultimos4 )

print(targeta("12345"))