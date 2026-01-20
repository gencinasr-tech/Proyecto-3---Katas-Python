# Escribe una función que calcule el factorial de un número de manera recursiva.

def factorial(numero):
    if numero ==1:
        return (1)
    

    if numero ==0:
        return (1)
    
    else: return ( numero *   (factorial(numero-1) ))
    

print (factorial(3))