class Animal:
    def __init__(self, nombre, sonido):
        self.nombre = nombre
        self.sonido = sonido

    def hacer_sonido(self):
        print(f"El animal {self.nombre} hace: {self.sonido}")


class Vaca(Animal):
    def __init__(self, nombre):
        super().__init__(nombre, "Muuu")

    def hacer_sonido(self):
        print(f"La vaca {self.nombre} hace: {self.sonido}")


class Perro(Animal):
    def __init__(self, nombre):
        super().__init__(nombre, "Guau guau")

    def hacer_sonido(self):
        print(f"El perro {self.nombre} ladra: {self.sonido}")


class Gato(Animal):
    def __init__(self, nombre):
        super().__init__(nombre, "Miau")

    def hacer_sonido(self):
        print(f"El gato {self.nombre} maúlla: {self.sonido}")


vaca = Vaca("Lola")
perro = Perro("Fido")
gato = Gato("Michi")

vaca.hacer_sonido()
perro.hacer_sonido()
gato.hacer_sonido()
