from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    UsuarioList,
    UsuarioDetail,
    UsuarioPerfil,
    RegistroUsuario,
    CustomTokenObtainPairView,
)

urlpatterns = [
    # Autenticación y registro
    path('login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('usuarios/registro/', RegistroUsuario.as_view(), name='registro_usuario'),

    # Perfil del usuario autenticado
    path('usuarios/perfil/', UsuarioPerfil.as_view(), name='perfil_usuario'),

    # CRUD de usuarios (solo admin)
    path('usuarios/', UsuarioList.as_view(), name='usuarios_list'),
    path('usuarios/<int:pk>/', UsuarioDetail.as_view(), name='usuario_detail'),
    
]
