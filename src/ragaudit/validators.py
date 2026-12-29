"""Validadores de documentos brasileiros (CPF e CNPJ)."""

CNPJ_FIRST_WEIGHTS = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
CNPJ_SECOND_WEIGHTS = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]


def only_digits(text):
    """Remove tudo que não for dígito e devolve só os números, como texto."""
    digits = ""
    for character in text:
        if character.isdigit():
            digits = digits + character
    return digits


def calculate_cpf_digit(digits, first_weight):
    """Calcula um dígito verificador do CPF.
       Peso do primeiro dígito (10 para o 1º verificador,
       11 para o 2º). Os pesos seguintes diminuem de 1 em 1.
    """
    total = 0
    weight = first_weight

    for digit in digits:
        total = total + int(digit) * weight
        weight = weight - 1

    remainder = (total * 10) % 11

    # resto 10 vira dígito 0.
    if remainder == 10:
        remainder = 0

    return remainder


def is_valid_cpf(text):
    """Diz se o texto é um CPF válido (com ou sem pontuação)."""
    digits = only_digits(text)

    # Um CPF tem exatamente 11 dígitos.
    if len(digits) != 11:
        return False

    if len(set(digits)) == 1:
        return False

    first_digit = calculate_cpf_digit(digits[:9], 10)
    if first_digit != int(digits[9]):
        return False

    # Só roda se o primeiro bater
    second_digit = calculate_cpf_digit(digits[:10], 11)
    if second_digit != int(digits[10]):
        return False

    return True


def calculate_cnpj_digit(digits, weights):
    """Calcula um dígito verificador do CNPJ.

       digits: texto só com os dígitos usados no cálculo (12 ou 13).
       weights: lista de pesos, do mesmo tamanho que 'digits'.
    """
    total = 0

    # zip(digits, weights) entrega os pares (1º dígito, 1º peso),
    # (2º dígito, 2º peso)... Cada volta do for recebe um par.
    for digit, weight in zip(digits, weights):
        total = total + int(digit) * weight

    remainder = total % 11

    if remainder < 2:
        return 0
    else:
        return 11 - remainder

def is_valid_cnpj(text):
    """Diz se o texto é um CNPJ válido (com ou sem pontuação)."""
    digits = only_digits(text)

    if len(digits) != 14:
        return False

    if len(set(digits)) == 1:
        return False

    first_digit = calculate_cnpj_digit(digits[:12], CNPJ_FIRST_WEIGHTS)
    if first_digit != int(digits[12]):
        return False

    second_digit = calculate_cnpj_digit(digits[:13], CNPJ_SECOND_WEIGHTS)
    if second_digit != int(digits[13]):
        return False

    return True
