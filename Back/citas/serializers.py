from rest_framework import serializers
from .models import Cita
from animales.serializers import AnimalSerializer
from veterinarios.serializers import VeterinarioSerializer

class CitaSerializer(serializers.ModelSerializer):
    animal = AnimalSerializer(read_only=True)
    veterinario = VeterinarioSerializer(read_only=True)
    animal_id = serializers.PrimaryKeyRelatedField(source='animal', queryset=AnimalSerializer.Meta.model.objects.all(), write_only=True)
    veterinario_id = serializers.PrimaryKeyRelatedField(source='veterinario', queryset=VeterinarioSerializer.Meta.model.objects.all(), write_only=True)

    class Meta:
        model = Cita
        fields = '__all__'
