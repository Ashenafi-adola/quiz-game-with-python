from django.urls import path
from .import views
urlpatterns = [
    path("index/<int:pk>",views.index, name="index"),
    path("", views.home, name="home"),
    path("score/", views.score, name="score")
]