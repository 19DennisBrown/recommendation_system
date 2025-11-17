

from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from .serializers import MovieSerializer
from .models import Movies
from rest_framework import status



class MovieCreate(APIView):
    
    def post(self, request):
        serializer = MovieSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            

class MovieList(APIView):
    
    def get(self, request):
        movies = Movies.objects.all()[:20]
        serializer = MovieSerializer(movies, many=True)
        return Response(
            # {"Movies List": serializer.data},
            {
              "count":len(serializer.data),
              "results":serializer.data,
              "next":None,
              "previous":None,
            },
            status=status.HTTP_200_OK
        )
    
class MoveDetail(APIView):
    def get(self, request,pk):
        movie = get_object_or_404(Movies, pk=pk)
        serializer = MovieSerializer(movie)
        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )
class MovieUpdate(APIView):
    
    def put(self, request, pk):
        movie = get_object_or_404(Movies, pk=pk)
        serializer = MovieSerializer(movie, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class MovieDelete(APIView):
    
    def delete(self, request, pk):
        movie = get_object_or_404(Movies, pk=pk)
        movie.delete()
        return Response(status=status.HTTP_404_NOT_FOUND)