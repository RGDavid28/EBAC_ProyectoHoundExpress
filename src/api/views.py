from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.http import JsonResponse
from rest_framework import status
from ehoundexpress.models import Guia
from .serializers import GuiaSerializer
import json
import traceback
from rest_framework.parsers import JSONParser, FormParser, MultiPartParser

# Alta de un producto
@api_view(['POST'])
def NewGuiaAPIView(request):
    parser_classes = [JSONParser, FormParser, MultiPartParser]

    try:
        data            = json.loads(request.body)
        id              = data.get('id')
        trackingNumber  = data.get('trackingNumber')
        origin          = data.get('origin')
        destination     = data.get('destination')
        currentStatus   = data.get('currentStatus')

        if id and trackingNumber is not None:
            print(id)
            print(trackingNumber)
            guia = Guia.objects.create(id=id, trackingNumber=trackingNumber,origin=origin,destination=destination, currentStatus=currentStatus)
            # Formatea y obtén el traceback completo
            return JsonResponse({'status': 'ok', 'mensaje': 'Guía creada exitosamente'},status=201)
#            return JsonResponse({'id': str(guia.id), 'trackingNumber': guia.trackingNumber, 'origin':guia.origin, 'destination':guia.destination, 'currentStatus':guia.currentStatus}, status=status.HTTP_201_CREATED)
        else:
            return JsonResponse({'error': 'Id and trackingNumbre are required'}, status=405)
    except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid request'}, status=405)
    except Exception as e:
           return JsonResponse({'error': str(e)}, status=500)