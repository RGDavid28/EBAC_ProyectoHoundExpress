from django.contrib import admin

from .models import Guia, GuiaE, Estatus, Usuario

# Register your models here.
admin.site.register(Guia)
admin.site.register(GuiaE)
admin.site.register(Estatus)
admin.site.register(Usuario)