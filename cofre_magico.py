class Jugador:
    def __init__(self, nombre):
        self.nombre = nombre
        self.inventario = []

    def recolectar(self, item):
        self.inventario.append(item)
        print(f"{self.nombre} ha recolectado {item}")

    def mostrar(self):
        print(f"{self.nombre} tiene {self.inventario}")


class Cofre:
    def __init__(self, nombre):
        self.nombre = nombre
        self.inventario = []

    def guardar(self, item, jugador):
        if item in jugador.inventario:
            jugador.inventario.remove(item)
            self.inventario.append(item)
            print(f"{jugador.nombre} guardó {item} en el cofre {self.nombre}")
            if item.lower() == "espada legendaria":
                print("¡Objeto legendario encontrado!")
        else:
            print(f"{jugador.nombre} no tiene {item}")

    def mostrar(self):
        print(f"{self.nombre} tiene {self.inventario}")


jugador = Jugador("Santiago")
cofre = Cofre("Cofre Mágico")

jugador.recolectar("Espada")
jugador.recolectar("Espada legendaria")
jugador.mostrar()

cofre.guardar("Espada", jugador)
cofre.mostrar()

cofre.guardar("Espada legendaria", jugador)
cofre.mostrar()
