from Usuarios import Usuario
from Computadora import Computadora

class Juego:

    opciones = {1:"Piedra",2:"Papel",3:"Tijera"}

    def __init__(self):
        self.usuario = Usuario("Jugador")
        self.pc = Computadora("PC")

    def jugar(self):

        print("=== PIEDRA PAPEL TIJERA ===\n")

        while self.usuario.esta_vivo() and self.pc.esta_vivo():

            print(f"Vidas -> Usuario:{self.usuario.obtener_vidas()} | PC:{self.pc.obtener_vidas()}")

            u = self.usuario.elegir_opcion()
            p = self.pc.elegir_opcion()

            print("Usuario:", Juego.opciones[u])
            print("PC:",Juego.opciones[p])

            if u == p:
                print("Empate\n")

            elif (u - p) % 3 == 1:
                self.pc.perder_vida()
                print("Ganaste la ronda\n")

            else:
                self.usuario.perder_vida()
                print("La PC gana la ronda\n")

        print("\n=== FIN DEL JUEGO ===")
        print("GANASTE" if self.usuario.esta_vivo() else "LA PC GANÓ")