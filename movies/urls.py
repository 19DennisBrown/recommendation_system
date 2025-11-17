

from django.urls import path
from .api_views import MoveDetail,MovieCreate, MovieDelete, MovieList, MovieUpdate

app_name = 'movies'

urlpatterns = [
    path('movies/',MovieList.as_view(), name="movie_list" ),
    path('movie/<int:pk>/',MoveDetail.as_view(), name="movie_detail" ),
    path('movie/create/',MovieCreate.as_view(), name="movie_create" ),
    path('movie/<int:pk>/update/',MovieUpdate.as_view(), name="movie_update" ),
    path('movie/<int:pk>/delete/',MovieDelete.as_view(), name="movie_delete" ),
]
