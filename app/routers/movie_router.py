from fastapi import APIRouter
from schemas.movie_schema import Movie
from services.movie_service import *

router = APIRouter(tags=["Filmes"])

@router.get("/movies", summary="Listar todos os filmes")
def listar_filmes():
    return get_all_movies_service()

@router.post("/movies", summary="Criar um novo filme")
def criar_filme(movie: Movie):
    return create_movie_service(movie)
    
@router.get("/movies/{movie_id}", summary="Buscar filme por ID")
def buscar_filme(movie_id: str):
    return get_movie_by_id_service(movie_id)

@router.put("/movies/{movie_id}", summary="Atualizar um filme")
def atualizar_filme(movie_id: str, movie: Movie):
    return update_movie_service(movie_id, movie)

@router.delete("/movies/{movie_id}", summary="Deletar um filme")
def deletar_filme(movie_id: str):
    return delete_movie_service(movie_id)