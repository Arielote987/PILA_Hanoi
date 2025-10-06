class Pila:
    def __init__(self):
        self.items = []

    def esta_vacia(self):
        return len(self.items) == 0

    def apilar(self, item):
        self.items.append(item)

    def desapilar(self):
        if not self.esta_vacia():
            return self.items.pop()
        else:
            return None

    def cima(self):
        if not self.esta_vacia():
            return self.items[-1]
        else:
            return None


def evaluar_posfija(expresion):
    pila = Pila()
    for token in expresion.split():
        if token.isdigit():  
            pila.apilar(int(token))
        else:  
            op2 = pila.desapilar()
            op1 = pila.desapilar()
            if token == '+': pila.apilar(op1 + op2)
            elif token == '-': pila.apilar(op1 - op2)
            elif token == '*': pila.apilar(op1 * op2)
            elif token == '/': pila.apilar(op1 / op2)
    return pila.desapilar()


def evaluar_prefija(expresion):
    pila = Pila()
    tokens = expresion.split()[::-1]  
    for token in tokens:
        if token.isdigit():
            pila.apilar(int(token))
        else: 
            op1 = pila.desapilar()
            op2 = pila.desapilar()
            if token == '+': pila.apilar(op1 + op2)
            elif token == '-': pila.apilar(op1 - op2)
            elif token == '*': pila.apilar(op1 * op2)
            elif token == '/': pila.apilar(op1 / op2)
    return pila.desapilar()



print("Posfija '3 4 * 5 +' =", evaluar_posfija("3 4 * 5 +"))  
print("Prefija '+ * 3 4 5' =", evaluar_prefija("+ * 3 4 5"))   
