from django.urls import path
from . import views

urlpatterns = [
    path("movies/", views.movies_tasks_view, name="movies_tasks"),
]