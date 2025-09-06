from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal, Base, engine
from .models import Usuario, Video, Arquivo, TermoGlossario

# Criar tabelas
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Projeto POO - API", version="1.0")

# Dependência para injetar DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"msg": "API do Projeto POO rodando 🚀"}

@app.get("/usuarios/")
def listar_usuarios(db: Session = Depends(get_db)):
    return db.query(Usuario).all()

@app.get("/videos/")
def listar_videos(db: Session = Depends(get_db)):
    return db.query(Video).all()

@app.get("/arquivos/")
def listar_arquivos(db: Session = Depends(get_db)):
    return db.query(Arquivo).all()

@app.get("/glossario/")
def listar_termos(db: Session = Depends(get_db)):
    return db.query(TermoGlossario).all()
