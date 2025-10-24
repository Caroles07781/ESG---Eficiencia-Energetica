from pydantic import BaseModel

class ProjetoEnergeticoBase(BaseModel):
    nome: str
    descricao: str | None = None
    economia_energia: float

class ProjetoEnergeticoCreate(ProjetoEnergeticoBase):
    pass

class ProjetoEnergeticoResponse(ProjetoEnergeticoBase):
    id: int

    model_config = {
        "from_attributes": True
}