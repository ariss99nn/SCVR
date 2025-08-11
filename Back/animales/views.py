from django.shortcuts import render
from .models import Animal
from .serializers import AnimalSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404

# from permisos.permisos import EsAdministrador, EsEmpleado, EsCliente

class AnimalList(APIView):
    # permission_classes = [EsAdministrador, EsEmpleado, EsCliente]
    
    def get(self, request):
        animales = Animal.objects.all()
        serializer = AnimalSerializer(animales, many=True, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)
    def post(self, request):
        serializer = AnimalSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)  

class AnimalDetail(APIView):
    # permission_classes = [ EsAdministrador, EsEmpleado, EsCliente]
    def get_object(self, pk):
        try:
            return Animal.objects.get(pk=pk)
        except Animal.DoesNotExist:
            raise Http404("Animal {} no encontrado".format(pk))
    def get(self, request, pk):
        animal = Animal.objects.get(pk=pk)
        serializer = AnimalSerializer(animal, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)
    def put(self, request, pk):
        animal = Animal.objects.get(pk=pk)
        serializer = AnimalSerializer(animal, data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def delete(self, request, pk):
        animal = Animal.objects.get(pk=pk)
        animal.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
