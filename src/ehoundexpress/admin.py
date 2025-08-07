from django.contrib import admin

from .models import Guia, Estatus, Usuario

# Register your models here.
admin.site.register(Guia)
admin.site.register(Estatus)
admin.site.register(Usuario)