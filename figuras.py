import math


def area(tipo, a, b=0):
    if tipo == "circulo":
        return 3.14159 * a * a
    elif tipo == "rectangulo":
        return a * b
    elif tipo == "triangulo":
        return a * b / 2
    else:
        return None


print(area("circulo", 5))
print(area("rectangulo", 4, 6))
print(area("triangulo", 3, 8))
