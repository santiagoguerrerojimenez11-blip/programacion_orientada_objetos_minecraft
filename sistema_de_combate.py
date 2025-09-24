class Personaje:
    def __init__(self, nombre, vida):
        self.nombre = nombre
        self.vida = vida

    def estado(self):
        print(f"{self.nombre} tiene {self.vida} de vida")


class Guerrero(Personaje):
    def __init__(self):
        super().__init__("Guerrero", 100)

    def atacar(self, objetivo):
        print(f"{self.nombre} ataca con espada a {objetivo.nombre}")
        objetivo.vida -= 10


class Arquero(Personaje):
    def __init__(self):
        super().__init__("Arquero", 100)

    def atacar(self, objetivo):
        print(f"{self.nombre} lanza una flecha a {objetivo.nombre}")
        objetivo.vida -= 20


class Mago(Personaje):
    def __init__(self):
        super().__init__("Mago", 100)

    def atacar(self, *objetivos):
        for obj in objetivos:
            print(f"{self.nombre} lanza un hechizo a {obj.nombre}")
            obj.vida -= 9


guerrero = Guerrero()
mago = Mago()
arquero = Arquero()

guerrero.estado()
mago.estado()
arquero.estado()

guerrero.atacar(arquero)
arquero.estado()

arquero.atacar(guerrero)
guerrero.estado()

mago.atacar(guerrero, arquero)
guerrero.estado()
arquero.estado()
