from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio_oferta_academica, name='inicio'),
    path('carreras/', views.ver_carreras, name='ver_carreras'),
    path('carreras/agregar/', views.agregar_carrera, name='agregar_carrera'),
    path('carreras/actualizar/<int:id>/', views.actualizar_carrera, name='actualizar_carrera'),
    path('carreras/borrar/<int:id>/', views.borrar_carrera, name='borrar_carrera'),
    path('carreras/<int:id>/', views.detalle_carrera, name='detalle_carrera'),
    path('contacto/', views.contacto, name='contacto'),
]