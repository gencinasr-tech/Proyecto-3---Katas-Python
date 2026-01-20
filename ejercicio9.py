# Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España. La lista de mascotas a excluir es ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]. Usa la función filter().

def animales(animal):
    animales_prohibidos= ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    filtrar = list(filter(lambda x: x not in animales_prohibidos, animal))
    return filtrar


print(animales(("Mapache", "jirafa", "Serpiente Pitón", "pex globo", "Oso")))