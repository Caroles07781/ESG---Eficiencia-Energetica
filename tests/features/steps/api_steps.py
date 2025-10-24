from behave import given, when, then
import requests

BASE_URL = "http://localhost:8000"

@given('a API está em execução')
def step_api_esta_em_execucao(context):
    response = requests.get(f"{BASE_URL}/docs")
    assert response.status_code in [200, 404]

@when('eu faço uma requisição GET para "{endpoint}"')
def step_faco_get(context, endpoint):
    context.response = requests.get(f"{BASE_URL}{endpoint}")

@when('eu faço uma requisição POST para "{endpoint}" com dados válidos')
def step_faco_post_valido(context, endpoint):
    payload = {"nome": "Projeto ESG Teste", "descricao": "Teste automatizado"}
    context.response = requests.post(f"{BASE_URL}{endpoint}", json=payload)

@when('eu faço uma requisição POST para "{endpoint}" com dados inválidos')
def step_faco_post_invalido(context, endpoint):
    payload = {"nome": ""}
    context.response = requests.post(f"{BASE_URL}{endpoint}", json=payload)

@then('o status code deve ser {status_code:d}')
def step_status_code(context, status_code):
    assert context.response.status_code == status_code

@then('a resposta deve conter uma lista de projetos')
def step_lista_projetos(context):
    data = context.response.json()
    assert isinstance(data, list)
