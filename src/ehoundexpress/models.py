from django.db import models

# Create your models here.
class GuiaE(models.Model):
    numeroGuia = models.CharField(max_length=50, unique=True)
    remitente = models.CharField(max_length=100)
    destinatario = models.CharField(max_length=100)
    origen = models.CharField(max_length=100)
    destino = models.CharField(max_length=100)
    peso = models.FloatField()
    fecha = models.DateField()
    estado = models.CharField(max_length=50)

    def __str__(self):
        return self.numeroGuia



class Guia(models.Model):
    id              = models.IntegerField(primary_key=True)
    trackingNumber  = models.CharField(max_length=15)
    origin          = models.CharField(max_length=100)
    destination     = models.CharField(max_length=100)
    createdAt       = models.DateTimeField(auto_now_add=True)
    updatedAt       = models.DateTimeField(auto_now=True)
    currentStatus   = models.CharField(max_length=20)

    def __str__(self):
        return self.id

class Estatus(models.Model):
    id              = models.IntegerField(primary_key=True)
 #   numeroGuia = models.CharField(max_length=50, unique=True)
    guideId         = models.IntegerField()
#   estado = models.CharField(max_length=50)
    status          = models.CharField(max_length=20)
    timestamp       = models.DateTimeField(auto_now=True)
    updatedBy       = models.CharField(max_length=20)
class Usuario(models.Model):
    id              = models.IntegerField(primary_key=True)
    name            = models.CharField(max_length=50)
    email           = models.CharField(max_length=50)
    password        = models.CharField(max_length=20)
    createdAt       = models.DateField(auto_now_add=True)
    updatedAt       = models.DateTimeField(auto_now=True)