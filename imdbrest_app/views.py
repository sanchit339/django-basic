from django.shortcuts import render
from django.http import JsonResponse
from .models import Movie

# Create your views here.
def movie_list(request):
    movies = Movie.objects.all()
    data = [
        {
            "title": movie.title,
            "description": movie.description,
            "release_year": movie.release_year
        }
        for movie in movies
    ]
    return JsonResponse({"movies": data})

def movie_detail(request, id):
    try:
        movie = Movie.objects.get(id=id)
        data = {
            "title": movie.title,
            "description": movie.description,
            "release_year": movie.release_year
        }
        return JsonResponse(data)
    except Movie.DoesNotExist:
        return JsonResponse({"error": "Movie not found"}, status=404)