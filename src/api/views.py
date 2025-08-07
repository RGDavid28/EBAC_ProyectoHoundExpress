from rest_framework import viewsets,status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from ehoundexpress.models import Guia
from .serializers import GuiaSerializer

class NewGuiaAPIView(APIView):
    def post(self, request):
        try:
            serializer = GuiaSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({"mensaje":"Dato Creados"}, status=status.HTTP_201_CREATED)
        except Exception as e:
            print(str(e))
            return Response({"mensaje":"Datos NO Creados"}, status=status.HTTP_400_BAD_REQUEST)

class ListGuiaAPIView(APIView):
    def get(self,request):
        try:
            lista_guias = Guia.objects.filter()
            serializer = GuiaSerializer(lista_guias, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            print(str(e))
            return Response({"mensaje":str(e)}, status=status.HTTP_400_BAD_REQUEST)

class UpdateGuiaAPIView(APIView):
    def patch(self, request, pk=None):
        try:
            guia = get_object_or_404(Guia, pk=pk)
            serializer = GuiaSerializer(guia, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data,status=status.HTTP_200_OK)
        except Exception as e:
            print(str(e))
            return Response({"mensaje":str(e)}, status=status.HTTP_400_BAD_REQUEST)

class DeleteGuiaAPIView(APIView):
    def delete(self, request, pk=None):
        try:
            guia = get_object_or_404(Guia, pk=pk)
            guia.delete()
            return Response({"mensaje":"Eliminado"},status=status.HTTP_200_OK)
        except Exception as e:
            print(str(e))
            return Response({"mensaje":str(e)}, status=status.HTTP_400_BAD_REQUEST)