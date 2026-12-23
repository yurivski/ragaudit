from ragaudit.validators import is_valid_cpf


def test_valid_cpf_with_punctuation():
    assert is_valid_cpf("284.246.096-03") is True


def test_valid_cpf_without_punctuation():
    assert is_valid_cpf("28424609603") is True


def test_cpf_with_wrong_check_digit():
    # Mesmo CPF com o último dígito trocado.
    assert is_valid_cpf("284.246.096-04") is False


def test_cpf_with_all_equal_digits():
    assert is_valid_cpf("111.111.111-11") is False


def test_cpf_with_wrong_length():
    assert is_valid_cpf("1234567890") is False
