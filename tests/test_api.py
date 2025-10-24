import requests
import jsonschema

BASE_URL = "http://localhost:8000"

# Exemplo de schema JSON esperado
project_schema = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "nome": {"type": "string"},
        "descricao": {"type": "string"},
    },
    "required": ["id", "nome", "descricao"]
}

def test_get_projetos_status():
    response = requests.get(f"{BASE_URL}/projetos")
    assert response.status_code == 200

def test_get_projetos_response_body():
    response = requests.get(f"{BASE_URL}/projetos")
    data = response.json()
    assert isinstance(data, list)

def test_get_projetos_json_schema():
    response = requests.get(f"{BASE_URL}/projetos")
    data = response.json()
    if len(data) > 0:
        jsonschema.validate(instance=data[0], schema=project_schema)
