from fastapi import FastAPI
from routers.movie_router import router

app = FastAPI(title="API de Catálogo de Filmes")

app.include_router(router)

@app.get("/", summary="Página Inicial", tags=["Principal"])
def pagina_inicial():
    return {"Mensagem": "FastAPI + MongoDB + Docker - API de Filmes"}