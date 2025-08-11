from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404
from .models import Cita    
from .serializers import CitaSerializer

class CitaList(APIView):
    def get(self, request):
        citas = Cita.objects.all()
        serializer = CitaSerializer(citas, many=True, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)
    def post(self, request):
        serializer = CitaSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)  

class CitaDetail(APIView):
    def get_object(self, pk):
        try:
            return Cita.objects.get(pk=pk)
        except Cita.DoesNotExist:
            raise Http404("Cita {} no encontrado".format(pk))
    def get(self, request, pk):
        cita = Cita.objects.get(pk=pk)
        serializer = CitaSerializer(cita, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)
    def put(self, request, pk):
        cita = Cita.objects.get(pk=pk)
        serializer = CitaSerializer(cita, data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def delete(self, request, pk):
        cita = Cita.objects.get(pk=pk)
        cita.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

# Create your views here.
