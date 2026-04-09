from pydantic import BaseModel

class Movie(BaseModel):
    titulo: str
    diretor: str
    ano_lancamento: int
    genero: str