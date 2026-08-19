import pytest
from operacoes import raiz_quadrada, somar, subtrair, multiplicar, dividir, calcular_media, pode_dividir


def test_somar():
    assert somar(10, 5) == 15


def test_subtrair():
    assert subtrair(10, 5) == 5


def test_multiplicar():
    assert multiplicar(10, 5) == 50


def test_dividir():
    assert dividir(10, 5) == 2


def test_dividir_por_zero():
    with pytest.raises(ValueError):
        dividir(10, 0)


def test_raiz_quadrada():
    assert raiz_quadrada(9) == 3.0

def test_raiz_quadrada_numero_negativo ():
    with pytest.raises(ValueError):
        raiz_quadrada(-4)

def test_calcular_media():
    numeros = [10, 20, 30]
    assert calcular_media(numeros) == pytest.approx(20)


def test_calcular_media_com_flutuantes():
    numeros = [10.5, 20.5, 30.5]
    assert calcular_media(numeros) == pytest.approx(20.5)


def test_pode_dividir_quando_divisor_nao_e_zero():
    assert pode_dividir(10, 2) is True


def test_pode_dividir_quando_divisor_e_zero():
    assert pode_dividir(10, 0) is False