# Escribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado (por defecto 5). La función debe calcular la media de los números en la lista y determinar si la media es mayor o igual que nota_aprobado. Si es así, el estado será "aprobado"; de lo contrario, "suspenso". La función debe devolver una tupla que contenga la media y el estado.

def nota_aprobado (notas, corte=5):
    media= sum(notas)/len(notas)
    if media < corte:
        return (round(media, 2), "Suspenso")
    else:  return (round(media, 2), "Aprobado")

print(nota_aprobado([9,9,9,9]))