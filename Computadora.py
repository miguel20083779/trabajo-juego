import random
from Jugador import Jugador

class Computadora(Jugador):
    def __init__(self, nombre):
        super().__init__(nombre)

    def elegir_opcion(self):
        return random.randint(1, 3)