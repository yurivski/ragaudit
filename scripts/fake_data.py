# Gerador de dados fictícios para teste da ferramenta
import json
import random
from pathlib import Path

from faker import Faker

QUANTITY = 100
SEED = 42

Faker.seed(SEED)
random.seed(SEED)

generator = Faker("pt_BR")

script_dir = Path(__file__).resolve().parent
root_dir = script_dir.parent

documents_dir = root_dir / "data" / "sintetico"
labels_dir = root_dir / "data" / "gabaritos"

documents_dir.mkdir(parents=True, exist_ok=True)
labels_dir.mkdir(parents=True, exist_ok=True)


def generate_digits(quantity):
    digits = ""
    for _ in range(quantity):
        digits = digits + random.choice("0123456789")
    return digits


def generate_cpf():
    cpf = generator.cpf()
    if random.random() < 0.7:
        return cpf
    return cpf.replace(".", "").replace("-", "")


def generate_cnpj():
    cnpj = generator.cnpj()
    if random.random() < 0.7:
        return cnpj
    return cnpj.replace(".", "").replace("/", "").replace("-", "")


def generate_phone():
    """Celular brasileiro em quatro formatos, um deles sem DDD."""
    area_code = random.choice(["21", "11", "31", "41", "61"])
    part_1 = "9" + generate_digits(4)
    part_2 = generate_digits(4)

    style = random.choice([1, 2, 3, 4])
    if style == 1:
        return f"({area_code}) {part_1}-{part_2}"
    elif style == 2:
        return f"{area_code}{part_1}{part_2}"
    elif style == 3:
        return f"{area_code} {part_1}-{part_2}"
    else:
        return f"{part_1}-{part_2}"


def build_service_record(number, name, cpf, email, phone, city):
    """Simulação de registro de atendimento em texto corrido."""
    return (
        f"Registro de atendimento número {number}. "
        f"O solicitante {name}, inscrito no CPF {cpf}, procurou a secretaria "
        f"para pedir a segunda via de um documento acadêmico. "
        f"O contato informado foi o e-mail {email} e o telefone {phone}. "
        f"O solicitante reside em {city} e relatou que o pedido anterior "
        f"não foi concluído por falta de documentação. "
        f"A secretaria orientou o envio dos comprovantes por e-mail e "
        f"registrou o prazo de dez dias úteis para a resposta. "
        f"Ficou combinado que o retorno seria feito pelo mesmo telefone, "
        f"preferencialmente no período da tarde, após a análise do pedido."
    )


def build_registration_form(number, name, cpf, email, phone, city):
    """Ficha cadastral em linhas curtas (dados soltos, sem frases)."""
    return (
        f"FICHA CADASTRAL Nº {number}\n"
        f"Nome: {name}\n"
        f"CPF: {cpf}\n"
        f"E-mail: {email}\n"
        f"Telefone: {phone}\n"
        f"Cidade: {city}\n"
        f"Observações: cadastro atualizado após conferência dos documentos "
        f"apresentados. O titular autorizou o contato por telefone e por "
        f"e-mail para tratar de assuntos relacionados ao curso."
    )


def build_contract(number, name, cpf, email, phone, company, cnpj):
    """Simulação de trecho de contrato com pessoa jurídica e representante."""
    return (
        f"CONTRATO DE PRESTAÇÃO DE SERVIÇOS Nº {number}\n\n"
        f"CONTRATADA: {company}, inscrita no CNPJ sob o número {cnpj}, "
        f"neste ato representada por {name}, portador do CPF {cpf}.\n\n"
        f"Cláusula 1. O objeto deste contrato é a prestação de serviços de "
        f"consultoria técnica, conforme o escopo acordado entre as partes.\n\n"
        f"Cláusula 2. As comunicações entre as partes serão feitas pelo "
        f"e-mail {email} ou pelo telefone {phone}, sendo consideradas "
        f"recebidas no dia útil seguinte ao envio."
    )


full_labels = []

count_by_type = {}

for number in range(1, QUANTITY + 1):
    name = generator.name()
    cpf = generate_cpf()
    cnpj = generate_cnpj()
    email = generator.email()
    phone = generate_phone()
    city = generator.city()
    company = generator.company()

    remainder = number % 3
    if remainder == 1:
        text = build_service_record(number, name, cpf, email, phone, city)
    elif remainder == 2:
        text = build_registration_form(number, name, cpf, email, phone, city)
    else:
        text = build_contract(number, name, cpf, email, phone, company, cnpj)

    candidates = [
        ("name", name),
        ("cpf", cpf),
        ("cnpj", cnpj),
        ("email", email),
        ("phone", phone),
    ]

    items = []
    for data_type, value in candidates:
        if value in text:
            items.append({"type": data_type, "value": value})
            count_by_type[data_type] = count_by_type.get(data_type, 0) + 1

    file_name = f"doc_{number:04d}.txt"
    path = documents_dir / file_name

    with open(path, "w", encoding="utf-8") as file:
        file.write(text)

    full_labels.append({"file": file_name, "items": items})
    full_labels.append({"file": file_name, "items": items})

labels_path = labels_dir / "gabarito_sintetico.json"
with open(labels_path, "w", encoding="utf-8") as file:
    json.dump(full_labels, file, ensure_ascii=False, indent=2)

print(f"Documentos gerados: {QUANTITY}")
print(f"Gabarito salvo em: {labels_path}")
print("Dados no gabarito, por tipo:")
for data_type, quantity in count_by_type.items():
    print(f"  {data_type}: {quantity}")
