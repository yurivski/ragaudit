from ragaudit.validators import is_valid_cpf, is_valid_cnpj

def test_valid_cpf_with_punctuation():
    assert is_valid_cpf("284.246.096-03") is True


def test_valid_cpf_without_punctuation():
    assert is_valid_cpf("28424609603") is True

def test_cpf_with_wrong_first_check_digit():
    # Primeiro dígito errado; o segundo combina com o errado.
    assert is_valid_cpf("284.246.096-11") is False

def test_cpf_with_wrong_check_digit():
    # Mesmo CPF com o último dígito trocado.
    assert is_valid_cpf("284.246.096-04") is False


def test_cpf_with_all_equal_digits():
    assert is_valid_cpf("111.111.111-11") is False


def test_cpf_with_wrong_length():
    assert is_valid_cpf("1234567890") is False


# teste de CNPG 

def test_valid_cnpj_with_punctuation():
    assert is_valid_cnpj("17.645.455/0001-67") is True


def test_valid_cnpj_without_punctuation():
    assert is_valid_cnpj("17645455000167") is True

def test_cnpj_with_wrong_first_check_digit():
    # Primeiro dígito errado; o segundo combina com o errado.
    assert is_valid_cnpj("17.645.455/0001-75") is False

def test_cnpj_with_wrong_check_digit():
    # Mesmo CPF com o último dígito trocado.
    assert is_valid_cnpj("17.645.455/0001-68") is False

def test_cnpj_with_all_equal_digits():
    assert is_valid_cnpj("00.000.000/0000-00") is False


def test_cnpj_with_wrong_length():
    assert is_valid_cnpj("1764545500016") is False
