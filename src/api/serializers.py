from rest_framework import serializers
from ehoundexpress.models import Guia

class GuiaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Guia
        fields = '__all__'