# Crea la clase Arbol
# Define un árbol genérico con un tronco y ramas como atributos.
# Métodos disponibles: crecer_tronco, nueva_rama, crecer_ramas, quitar_rama, info_arbol.
# Código a seguir:   He usado la ia en este porque la vrd es que me perdí mucho con las instruciciones y luego ví que era supersencillo todo.


class Arbol:
    # Inicializar un árbol con un tronco de longitud 1 y una lista vacía de ramas.
    def __init__(self):
        self.tronco = 1
        self.ramas = []

    # Implementar el método crecer_tronco para aumentar la longitud del tronco en una unidad.
    def crecer_tronco(self):
        self.tronco += 1
        
    # Implementar el método nueva_rama para agregar una nueva rama de longitud 1 a la lista de ramas
    def nueva_rama(self):
        self.ramas.append(1)

    # Implementar el método crecer_ramas para aumentar en una unidad la longitud de todas las ramas existentes.
    def crecer_ramas(self):
        self.ramas = [r + 1 for r in self.ramas]

    # Implementar el método quitar_rama para eliminar una rama en una posición específica.
    def quitar_rama(self, posicion):
            self.ramas.pop(posicion)

    # Implementar el método info_arbol para devolver información sobre la longitud del tronco, el número de ramas y sus longitudes.
    def info_arbol(self):
       
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitud_ramas": self.ramas
        }

mi_arbol = Arbol()

mi_arbol.crecer_tronco()

mi_arbol.nueva_rama()

mi_arbol.crecer_ramas()

mi_arbol.nueva_rama()
mi_arbol.nueva_rama()

mi_arbol.quitar_rama(2)


print(mi_arbol.info_arbol())