class Vidas:

    def __init__(self, vidas=5):
        self.vidas = vidas


    def perder_vida(self): 
        if self.vidas > 0:
             self.vidas -= 1
       
    def obtener_vidas(self):
        return self.vidas

    def esta_vivo(self):
        return self.vidas > 0