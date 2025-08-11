from django.db import models

class Animal(models.Model):
    nombre = models.CharField(max_length=100)
    raza = models.CharField(max_length=100)
    color = models.CharField(max_length=100)
    peso = models.IntegerField()
    imagen = models.ImageField(upload_to='animales/', blank=True, null=True)

    def __str__(self):
        return self.nombre