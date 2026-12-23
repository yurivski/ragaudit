import json
from pathlib import Path

from ragaudit.validators import is_valid_cpf

.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
GABARITO_PATH = PROJECT_ROOT / "data" / "gabaritos" / "gabarito_sintetico.json"


def test_every_cpf_in_synthetic_gabarito_is_valid():
    with open(GABARITO_PATH, "r", encoding="utf-8") as file:
        gabarito = json.load(file)

    invalid_cpfs = []

    # Os nomes no JSON devem conferir com as chaves ("items", "type", "value")
    for document in gabarito:
        for item in document["items"]:
            if item["type"] == "cpf":
                if not is_valid_cpf(item["value"]):
                    invalid_cpfs.append(item["value"])

    # Se a lista não estiver vazia, o teste falha e mostra
    # a mensagem com os CPFs problemáticos.
    assert invalid_cpfs == [], f"CPFs inválidos no gabarito: {invalid_cpfs}"
