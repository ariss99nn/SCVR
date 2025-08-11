from rest_framework import permissions

class EsAdministrador(permissions.BasePermission):
    """
    Permiso para administradores:
    - Acceso total si el rol es 'administrador'.
    """
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            getattr(request.user, 'rol', None) == 'administrador'
        )

    def has_object_permission(self, request, view, obj):
        return self.has_permission(request, view)


class EsEmpleado(permissions.BasePermission):
    """
    Permiso para veterinarios o administradores.
    """
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            getattr(request.user, 'rol', None) in ['veterinario', 'administrador']
        )

    def has_object_permission(self, request, view, obj):
        return self.has_permission(request, view)


class EsCliente(permissions.BasePermission):
    """
    Permiso para clientes:
    - Lectura de su perfil u otros datos permitidos.
    - Puede modificar/eliminar solo sus propios datos.
    """
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            getattr(request.user, 'rol', None) == 'cliente'
        )

    def has_object_permission(self, request, view, obj):
        # Siempre permitir lectura de datos si es cliente autenticado
        if request.method in permissions.SAFE_METHODS:
            return True

        # Si el objeto es un Usuario, comparar ID
        if hasattr(obj, 'id') and obj.id == request.user.id:
            return True

        # Si el objeto tiene un campo usuario, comparar con ese
        if hasattr(obj, 'usuario') and obj.usuario == request.user:
            return True

        return False
