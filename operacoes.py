import math
def somar (a,b):
    return a + b

def subtrair (a,b):
    return a - b

def multiplicar (a,b):
    return a * b

def dividir (a,b):
    if b == 0:
        raise ValueError("Não é possivel dividir por 0")
    return a / b

def raiz_quadrada(numero):
    if numero < 0:
        raise ValueError("Não é possivel calcular a raiz de um número negativo")

    return math.sqrt(numero)

def calcular_media(lista_numeros):
    return sum(lista_numeros) / len(lista_numeros)

def pode_dividir(a, b):
    if b != 0:
        return True
    else:
        return False
