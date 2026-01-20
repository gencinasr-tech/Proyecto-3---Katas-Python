# Escribe un programa en Python que cree una lista de diccionarios con información de estudiantes (nombre, edad, calificación) y use filter para extraer a los estudiantes con una calificación mayor o igual a 90.

estudiantes = [
    {"nombre": "Juan", "edad": 20, "calificacion": 85}, 
    {"nombre": "Ana", "edad": 22, "calificacion": 95},  
    {"nombre": "Luis", "edad": 21, "calificacion": 90}   
]

excelentes= list(filter(lambda x: x["calificacion"] >=90, estudiantes))

print(excelentes)