# Crea la clase UsuarioBanco
# Representa a un usuario de un banco con su nombre, saldo y si tiene o no cuenta corriente.
# Métodos: retirar_dinero, transferir_dinero, agregar_dinero. (Este fue del tiron y super facil por que es super parecido al anterior)


class banco:
    # Inicializar un usuario con nombre, saldo y un indicador (True o False) de cuenta corriente.
    def __init__(self, nombre, saldo):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente= True

        # Implementar retirar_dinero para sustraer dinero del saldo, lanzando un error si no es posible.
    def retirar_dinero(self, cantidad):
        self.cantidad = cantidad
        if cantidad > self.saldo:
            raise ValueError("Saldo insuficiente")
        else: self.saldo -= cantidad

        # Implementar agregar_dinero para aumentar el saldo del usuario.
    def agregar_saldo(self, cantidad):
        self.saldo += cantidad

        # Implementar transferir_dinero para transferir dinero desde otro usuario, lanzando un error en caso de fallo.
    def transferir_dinero(self, otro_susuario, cantidad):
        self.retirar_dinero(cantidad)
        otro_susuario.agregar_saldo(cantidad)
    
alicia = banco("Alicia", 100)
bob = banco("Bob", 50)
bob.agregar_saldo(20)
bob.transferir_dinero(alicia, 80)
alicia.retirar_dinero(50)


print (f"Saldo de alicia: {alicia.saldo} €")
print (f"Saldo de bob: {bob.saldo} €")