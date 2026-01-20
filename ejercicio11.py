# Escribe un programa que pida al usuario que introduzca su edad. Si el usuario ingresa un valor no numérico o un valor fuera del rango esperado (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones adecuadamente.

def pedir_edad():
    while True:
        try:
            edad = int(input("Introduce tu edad: "))
            if edad < 0 or edad > 120:
                raise ValueError("La edad debe estar entre 0 y 120.")
            
            # Aqui aun no sabia q se podia hacer lo de la f "" lo busque, lo entendí y lo apliqué, tmb aprendí lo de cambiar de nombre en el except para q sea mas facil usarlo 

            print(f"Edad registrada: {edad}")
            break
        except ValueError as a:
            print(f"Error: {a}. Inténtalo de nuevo.")

pedir_edad()