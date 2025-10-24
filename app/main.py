from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import models, schemas, crud, database

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="API ESG - Eficiência Energética")

@app.get("/")
def read_root():
    return {"mensagem": "API ESG rodando com sucesso!"}

@app.get("/projetos", response_model=list[schemas.ProjetoEnergeticoResponse])
def listar_projetos(db: Session = Depends(database.get_db)):
    return crud.get_projetos(db)

@app.post("/projetos", response_model=schemas.ProjetoEnergeticoResponse)
def criar_projeto(projeto: schemas.ProjetoEnergeticoCreate, db: Session = Depends(database.get_db)):
    return crud.create_projeto(db, projeto)