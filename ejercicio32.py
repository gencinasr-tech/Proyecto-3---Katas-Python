# Crea una función que tome un nombre completo y una lista de empleados, busque el nombre en la lista y devuelva el puesto del empleado si se encuentra; de lo contrario, devuelve un mensaje indicando que la persona no trabaja aquí.

def empleados(persona,empleados):


    if persona in empleados:
        return( empleados[persona])
    else: return("Esa persona no trabaja aquí")

datos = {
    "Ana Garcia": "Gerente",
    "Luis Perez": "Desarrollador",
    "Maria Lopez": "Contadora"
        }

print(empleados("Ana Garcia",datos))
