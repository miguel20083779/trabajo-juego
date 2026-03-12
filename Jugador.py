from Vidas import Vidas

class Jugador:

    def __init__(self, nombre):
        self.nombre = nombre
        self.vidas = Vidas()

    def perder_vida(self):
        self.vidas.perder_vida()

    def obtener_vidas(self):
        return self.vidas.obtener_vidas()

    def esta_vivo(self):
        return self.vidas.esta_vivo()