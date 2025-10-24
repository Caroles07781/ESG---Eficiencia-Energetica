from sqlalchemy.orm import Session
from . import models, schemas

def get_projetos(db: Session):
    return db.query(models.ProjetoEnergetico).all()

def get_projeto(db: Session, projeto_id: int):
    return db.query(models.ProjetoEnergetico).filter(models.ProjetoEnergetico.id == projeto_id).first()

def create_projeto(db: Session, projeto: schemas.ProjetoEnergeticoCreate):
    db_projeto = models.ProjetoEnergetico(**projeto.dict())
    db.add(db_projeto)
    db.commit()
    db.refresh(db_projeto)
    return db_projeto