from django.urls import path
from . import views

urlpatterns = [
    path('function', views.hello),
    path('class', views.Hi.as_view()),
    path('regervation/', views.home)
]

