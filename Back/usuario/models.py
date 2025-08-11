from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    direccion = models.CharField(max_length=100)
    rol = models.CharField(
        max_length=30,
        choices=[
            ('veterinario', 'Veterinario'),
            ('administrador', 'Administrador'),
            ('cliente', 'Cliente')
        ],
        default='cliente'
    )
    imagen = models.ImageField(upload_to='usuarios/', blank=True, null=True)

    REQUIRED_FIELDS = ['email', 'nombre', 'apellido', 'telefono', 'direccion', 'rol']

    def __str__(self):
        return f"{self.nombre} {self.apellido}"