def calcular_preco_final(preco_base, cupom=None, frete_gratis=False):
    if preco_base <= 0:
        raise ValueError("O preço base deve ser maior que zero")

    if cupom == "PROMO10":
        preco = preco_base * 0.90
    elif cupom == "PROMO20":
        preco = preco_base * 0.80
    else:
        preco = preco_base

    # Frete
    if frete_gratis or preco > 500:
        frete = 0
    else:
        frete = 20

    return preco + frete