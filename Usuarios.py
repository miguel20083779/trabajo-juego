from Jugador import Jugador

class Usuario(Jugador):
    def _init_(self, nombre):
    
        super()._init_(nombre) 

    def elegir_opcion(self):
        while True:
            try:
                opcion = int(input("Elige (1: Piedra, 2: Papel, 3: Tijera): "))
                if opcion in [1, 2, 3]:
                    return opcion
                else:
                    print("Opción inválida")
            except ValueError:
                print("Debes ingresar un número")