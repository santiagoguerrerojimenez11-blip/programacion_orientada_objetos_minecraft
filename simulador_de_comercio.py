class Aldeano:
    def __init__(self, nombre):
        self.nombre = nombre
        self.inventario = []

    def intercambiar(self, item, jugador):
        if item in jugador.inventario:
            jugador.inventario.remove(item)
            self.inventario.append(item)
            print(f"{jugador.nombre} ha dado {item} a {self.nombre}")
        else:
            print(f"{jugador.nombre} no tiene {item}")


class Jugador:
    def __init__(self, nombre):
        self.nombre = nombre
        self.inventario = []

    def recolectar(self, item):
        self.inventario.append(item)
        print(f"{self.nombre} ha recolectado {item}")

    def mostrar_inventario(self):
        print(f"Inventario de {self.nombre}: {self.inventario}")


jugador = Jugador("Santiago")
aldeano = Aldeano("Pedro")

jugador.recolectar("Manzana")
jugador.recolectar("Espada")
jugador.mostrar_inventario()

aldeano.intercambiar("Manzana", jugador)

jugador.mostrar_inventario()
print(f"Inventario de {aldeano.nombre}: {aldeano.inventario}")
