import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
GABARITOS_DIR = PROJECT_ROOT / "data" / "gabaritos"

VALID_TYPES = {"name", "cpf", "cnpj", "email", "phone", "not_pii"}


def test_gabarito_files_follow_the_schema():
    gabarito_paths = list(GABARITOS_DIR.glob("*.json"))
    assert gabarito_paths != [], "Nenhum gabarito encontrado em data/gabaritos"

    problems = []

    for gabarito_path in gabarito_paths:
        with open(gabarito_path, "r", encoding="utf-8") as file:
            gabarito = json.load(file)

        for document in gabarito:
            if "file" not in document or "items" not in document:
                problems.append(
                    f"{gabarito_path.name}: documento sem 'file' ou 'items': {document}"
                )
                continue

            for item in document["items"]:
                if "type" not in item or "value" not in item:
                    problems.append(
                        f"{gabarito_path.name} / {document['file']}: item sem 'type' ou 'value': {item}"
                    )
                elif item["type"] not in VALID_TYPES:
                    problems.append(
                        f"{gabarito_path.name} / {document['file']}: tipo desconhecido '{item['type']}'"
                    )

    # Se a lista tiver algo, o teste falha e mostra todos os
    # problemas de uma vez, um por linha.
    assert problems == [], "Problemas no gabarito:\n" + "\n".join(problems)
