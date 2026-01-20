# Escribe un programa que pida al usuario dos números e intente dividirlos. Si el usuario ingresa un valor no numérico o intenta dividir por cero, maneja esas excepciones de manera adecuada y muestra un mensaje indicando si la división fue exitosa o no.

def programa_division(numero1, numero2):
    try:
       
        resultado = numero1 / numero2
        print("El resultado es:", resultado)

    except ZeroDivisionError:
        print("¡Error! Matemáticamente imposible dividir por cero.")

    except TypeError:
        print("¡Error! Tienes que escribir numeros válidos.")

# El unico problema q le encuntro es si yo escribo un hola sin comillas pone nameerror y como python rrecore de arriba abajo ps no encuantra el except si le pongo un nameerror y si lo pongo fuera ya no se ejecuta bien el programa... asi q lo he dejado asi q creo q es lo q pide el ejercicio

programa_division(8,2)