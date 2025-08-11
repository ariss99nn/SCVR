from django.db import models
from veterinarios.models import Veterinario
from animales.models import Animal

class Cita(models.Model):
    fecha = models.DateField()
    hora = models.TimeField(blank=True, null=True)
    precio = models.IntegerField()
    observaciones = models.TextField()
    animal = models.ForeignKey(Animal, on_delete=models.CASCADE, related_name='citas')
    veterinario = models.ForeignKey(Veterinario, on_delete=models.CASCADE, related_name='citas')

    def __str__(self):
        return f"{self.fecha} - {self.animal.nombre} con {self.veterinario.nombre}"