from django.urls import path
from .views import AnimalList, AnimalDetail

urlpatterns = [
    path('animales/', AnimalList.as_view(), name='animales-list'),
    path('animales/<int:pk>/', AnimalDetail.as_view(), name='animales-detail'),
]