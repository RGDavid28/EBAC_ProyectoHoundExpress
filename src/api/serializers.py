from rest_framework import serializers
from ehoundexpress.models import GuiaE

class GuiaSerializer(serializers.ModelSerializer):
    class Meta:
        model = GuiaE
        fields = '__all__'
