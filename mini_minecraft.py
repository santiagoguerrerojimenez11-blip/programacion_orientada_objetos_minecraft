class Entidad:
    def __init__(self, nombre, vida):
        self.nombre = nombre
        self.vida = vida

    def estado(self):
        print(f"{self.nombre} tiene {self.vida} de vida")


class Jugador(Entidad):
    def __init__(self, nombre):
        super().__init__(nombre, 100)
        self.inventario = []

    def recolectar(self, item):
        self.inventario.append(item)
        print(f"{self.nombre} ha recolectado {item}")

    def mostrar_inventario(self):
        print(f"Inventario de {self.nombre}: {self.inventario}")


class Zombie(Entidad):
    def __init__(self):
        super().__init__("Zombie", 100)

    def atacar(self, objetivo):
        print(f"{self.nombre} ataca a {objetivo.nombre}")
        objetivo.vida -= 10


Steve = Jugador("Steve")
zombie = Zombie()

Steve.estado()
zombie.estado()

zombie.atacar(Steve)
Steve.estado()

Steve.recolectar("Diamante")
Steve.recolectar("Espada")

Steve.mostrar_inventario()
