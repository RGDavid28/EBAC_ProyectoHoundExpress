from django.db import models

# Create your models here.
class Guia(models.Model):
    id              = models.IntegerField(primary_key=True)
    trackingNumber  = models.CharField(max_length=15)
    origin          = models.CharField(max_length=100)
    destination     = models.CharField(max_length=100)
    createdAt       = models.DateTimeField(auto_now_add=True)
    updatedAt       = models.DateTimeField(auto_now=True)
    currentStatus   = models.CharField(max_length=20)

#    def __str__(self):
#        return self.id

class Estatus(models.Model):
    id              = models.IntegerField(primary_key=True)
    guideId         = models.IntegerField()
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