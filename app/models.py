from sqlalchemy import Column, Integer, String, Float
from .database import Base

class ProjetoEnergetico(Base):
    __tablename__ = "projetos_energeticos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    descricao = Column(String)
    economia_energia = Column(Float)