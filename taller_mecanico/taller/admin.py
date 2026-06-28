from django.contrib import admin
from .models import Auto, Servicio
# Register your models here.

@admin.register(Auto)
class AutoAdmin(admin.ModelAdmin):
    list_display = ('propietario', 'telefono', 'placa', 'marca', 'modelo')
    search_fields = ('propietario', 'placa', 'marca')
    list_filter = ('marca',)

@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display = ('auto', 'fecha', 'costo', 'estado')
    search_fields = ('auto__propietario', 'auto__placa', 'descripcion')
    list_filter = ('estado',)