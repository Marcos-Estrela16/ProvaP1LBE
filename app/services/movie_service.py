from database.database import movies_collection
from schemas.movie_schema import Movie
from bson import ObjectId

def get_all_movies_service():
    movies = list(movies_collection.find({}, {"_id": 0}))
    return movies

def create_movie_service(movie: Movie):
    new_movie = movie.model_dump()
    result = movies_collection.insert_one(new_movie)
    return {"message": "Filme cadastrado com sucesso!", "id": str(result.inserted_id)}

def get_movie_by_id_service(movie_id: str):
    movie = movies_collection.find_one({"_id": ObjectId(movie_id)}, {"_id": 0})
    return movie

def update_movie_service(movie_id: str, movie: Movie):
    movies_collection.update_one({"_id": ObjectId(movie_id)}, {"$set": movie.model_dump()})
    return {"message": "Filme atualizado com sucesso!"}

def delete_movie_service(movie_id: str):
    movies_collection.delete_one({"_id": ObjectId(movie_id)})
    return {"message": "Filme deletado com sucesso!"}