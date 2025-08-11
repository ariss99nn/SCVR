from django.urls import path
from .views import VeterinarioList, VeterinarioDetail

urlpatterns = [
    path('veterinarios/', VeterinarioList.as_view(), name='veterinarios-list'),
    path('veterinarios/<int:pk>/', VeterinarioDetail.as_view(), name='veterinarios-detail'),
]   