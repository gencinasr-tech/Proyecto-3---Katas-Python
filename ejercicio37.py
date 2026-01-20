# Genera un programa que nos indique si es de noche, de día o de tarde según la hora proporcionada por el usuario.

hora = int(input("Indica una hora del día (0-23)): "))
if hora >=6 and hora <=12:
    print ("DIA")
elif hora >=13 and hora <=20:
    print ("TARDE")
else:
    print ("NOCHE") 