# Validadores de documentos brasileiros (CPF e CNPJ).

def only_digits(text):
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

    # Regra do CPF: resto 10 vira dígito 0.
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
