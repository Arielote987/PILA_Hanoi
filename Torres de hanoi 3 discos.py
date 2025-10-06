class Pila:
    def __init__(self, nombre):
        self.items = []
        self.nombre = nombre

    def esta_vacia(self):
        return len(self.items) == 0

    def apilar(self, item):
        self.items.append(item)

    def desapilar(self):
        if not self.esta_vacia():
            return self.items.pop()
        else:
            return None

    def __str__(self):
        return f"{self.nombre}: {self.items}"


def mover_disco(origen, destino):
    disco = origen.desapilar()
    destino.apilar(disco)
    print(f"Mover disco {disco} de {origen.nombre} a {destino.nombre}")


def hanoi(n, origen, auxiliar, destino):
    if n == 1:
        mover_disco(origen, destino)
    else:
        hanoi(n-1, origen, destino, auxiliar)
        mover_disco(origen, destino)
        hanoi(n-1, auxiliar, origen, destino)


A = Pila("A")
B = Pila("B")
C = Pila("C")


for disco in range(3, 0, -1):
    A.apilar(disco)

print("Torres iniciales:")
print(A, B, C, "\n")

hanoi(3, A, B, C)

print("\nTorres finales:")
print(A, B, C)
