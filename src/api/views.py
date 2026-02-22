#  from rest_framework import generics
from rest_framework import viewsets
from ehoundexpress.models import GuiaE
from .serializers import GuiaSerializer

# class GuiaCreateView(generics.CreateAPIView):
class GuiaViewSet(viewsets.ModelViewSet):
    queryset = GuiaE.objects.all()
    serializer_class = GuiaSerializer
    lookup_field = "numeroGuia"