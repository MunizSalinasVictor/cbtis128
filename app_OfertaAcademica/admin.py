from django.contrib import admin
from .models import Carrera, Modulo, Contacto

@admin.register(Carrera)
class CarreraAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'area', 'activa', 'fecha_creacion']
    list_filter = ['area', 'activa', 'fecha_creacion']
    search_fields = ['titulo', 'descripcion']
    readonly_fields = ['fecha_creacion', 'fecha_actualizacion']
    list_editable = ['activa']

@admin.register(Modulo)
class ModuloAdmin(admin.ModelAdmin):
    list_display = ['nombre_modulo', 'carrera', 'duracion_horas', 'orden']
    list_filter = ['carrera']
    search_fields = ['nombre_modulo', 'carrera__titulo']
    list_editable = ['orden', 'duracion_horas']

@admin.register(Contacto)
class ContactoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'email', 'carrera_interes', 'fecha_contacto']
    list_filter = ['carrera_interes', 'fecha_contacto']
    search_fields = ['nombre', 'email', 'carrera_interes__titulo']
    readonly_fields = ['fecha_contacto']