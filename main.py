from fastapi import FastAPI
from sqlmodel import Session, select
from database import engine, create_db
from models import Usuario, Libro

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db()

# CRUD Usuarios
@app.post("/usuarios/")
def crear_usuario(usuario: Usuario):
    with Session(engine) as session:
        session.add(usuario)
        session.commit()
        session.refresh(usuario)
        return usuario

@app.get("/usuarios/")
def listar_usuarios():
    with Session(engine) as session:
        return session.exec(select(Usuario)).all()

# CRUD Libros
@app.post("/libros/")
def crear_libro(libro: Libro):
    with Session(engine) as session:
        session.add(libro)
        session.commit()
        session.refresh(libro)
        return libro

@app.get("/libros/")
def listar_libros():
    with Session(engine) as session:
        return session.exec(select(Libro)).all()