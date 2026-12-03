"""Cálculo de áreas de figuras geométricas (versión refactorizada)."""
import math


def area_circulo(radio):
    return math.pi * radio ** 2


def area_rectangulo(base, altura):
    return base * altura


def area_triangulo(base, altura):
    return base * altura / 2


def main():
    print(f"Área del círculo: {area_circulo(5):.2f}")
    print(f"Área del rectángulo: {area_rectangulo(4, 6):.2f}")
    print(f"Área del triángulo: {area_triangulo(3, 8):.2f}")


if __name__ == "__main__":
    main()
