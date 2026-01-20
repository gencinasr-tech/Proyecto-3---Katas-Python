# Escribe un programa en Python que utilice condicionales para determinar el monto final de una compra en una tienda en línea, después de aplicar un descuento. El programa debe:
#     a. Solicitar al usuario el precio original de un artículo.
#     b. Preguntar si tiene un cupón de descuento (respuesta sí o no).
#     c. Si la respuesta es sí, solicitar el valor del cupón de descuento.
#     d. Aplicar el descuento al precio original, siempre que el valor del cupón sea válido (mayor a cero).
#     e. Mostrar el precio final de la compra, considerando o no el descuento.
#     f. Usar estructuras de control de flujo (if, elif, else) para llevar a cabo las acciones.

Precio_original = float(input("Indica el precio original del producto: "))
tienes_descuento = input("¿Tienes un descuento? (si/no): ")
if tienes_descuento=="si":
     descuento =float(input("Indica el porcentaje de descuento (sin el símbolo %): "))
     if descuento >0:
        precio_final = Precio_original - (Precio_original * descuento / 100)
        print (f" Precio_original: {Precio_original}")
        print (f" descuento: {descuento} %")
        print (f" precio_final: {precio_final}")
     else:
        precio_final = Precio_original
        print (f" Precio_original: {Precio_original}")
else:
        precio_final = Precio_original
        print (f" Precio_original: {Precio_original}")
