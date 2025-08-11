from django.db import models

class Veterinario(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    imagen = models.ImageField(upload_to='imagenes/', blank=True, null=True)
    disponible = models.BooleanField(default=True)
    telefono = models.CharField(max_length=20)  # cambio para permitir +57, guiones, etc.
    direccion = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"