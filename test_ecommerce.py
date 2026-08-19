import pytest
from ecommerce import calcular_preco_final


def test_preco_sem_cupom():
    resultado = calcular_preco_final(100)
    assert resultado == 120


def test_preco_com_cupom_10():
    resultado = calcular_preco_final(100, "PROMO10")
    assert resultado == pytest.approx(110)


def test_preco_com_cupom_20():
    resultado = calcular_preco_final(100, "PROMO20")
    assert resultado == pytest.approx(100)


def test_cupom_invalido():
    resultado = calcular_preco_final(100, "INVALIDO")
    assert resultado == 120


def test_preco_negativo():
    with pytest.raises(ValueError):
        calcular_preco_final(-100)


def test_preco_zero():
    with pytest.raises(ValueError):
        calcular_preco_final(0)


def test_frete_gratis_parametro():
    resultado = calcular_preco_final(100, frete_gratis=True)
    assert resultado == 100


def test_frete_gratis_por_valor():
    resultado = calcular_preco_final(600)
    assert resultado == 600


def test_preco_exatamente_500_paga_frete():
    resultado = calcular_preco_final(500)
    assert resultado == 520


def test_desconto_deixa_preco_abaixo_de_500():
    resultado = calcular_preco_final(600, "PROMO20")
    assert resultado == pytest.approx(500)