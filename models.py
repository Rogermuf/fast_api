from sqlmodel import SQLModel, Field

class Usuario(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    nombre: str
    correo: str

class Libro(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    titulo: str
    autor: str