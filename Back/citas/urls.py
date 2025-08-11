from django.urls import path
from .views import CitaList, CitaDetail

urlpatterns = [
    path('citas/', CitaList.as_view(), name='citas-list'),
    path('citas/<int:pk>/', CitaDetail.as_view(), name='citas-detail'),
]   