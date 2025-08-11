
from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.http import Http404
from .models import Veterinario
from .serializers import VeterinarioSerializer
from permisos.permisos import EsAdministrador, EsEmpleado, EsCliente

class VeterinarioList(APIView):
    
    def get_permissions(self):
        if self.request.method in permissions.SAFE_METHODS:
            # Permite acceso público a GET, HEAD, OPTIONS
            return [permissions.AllowAny()]
        else:
            # Para POST, PUT, DELETE requiere autenticación
            return [permissions.IsAuthenticated()]
    
    permission_classes = [EsAdministrador | EsEmpleado | EsCliente]
    def get(self, request):
        veterinarios = Veterinario.objects.all()
        serializer = VeterinarioSerializer(veterinarios, many=True, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)
    def post(self, request):
        serializer = VeterinarioSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)  

class VeterinarioDetail(APIView):
    permission_classes = [EsAdministrador | EsEmpleado]
    def get_object(self, pk):
        try:
            return Veterinario.objects.get(pk=pk)
        except Veterinario.DoesNotExist:
            raise Http404("Veterinario {} no encontrado".format(pk))
    def get(self, request, pk):
        veterinario = Veterinario.objects.get(pk=pk)
        serializer = VeterinarioSerializer(veterinario, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)
    def put(self, request, pk):
        veterinario = Veterinario.objects.get(pk=pk)
        serializer = VeterinarioSerializer(veterinario, data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def delete(self, request, pk):
        veterinario = Veterinario.objects.get(pk=pk)
        veterinario.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
