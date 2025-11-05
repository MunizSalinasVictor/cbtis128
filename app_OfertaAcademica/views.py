from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Carrera, Modulo, Contacto
from .forms import CarreraForm, ModuloForm, ContactoForm

def inicio_oferta_academica(request):
    carreras = Carrera.objects.filter(activa=True)
    return render(request, 'inicio.html', {'carreras': carreras})

def agregar_carrera(request):
    if request.method == 'POST':
        form = CarreraForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Carrera agregada exitosamente.')
            return redirect('ver_carreras')
    else:
        form = CarreraForm()
    return render(request, 'carreras/agregar_carrera.html', {'form': form})

def ver_carreras(request):
    carreras = Carrera.objects.all().order_by('area', 'titulo')
    return render(request, 'carreras/ver_carreras.html', {'carreras': carreras})

def actualizar_carrera(request, id):
    carrera = get_object_or_404(Carrera, id=id)
    if request.method == 'POST':
        form = CarreraForm(request.POST, request.FILES, instance=carrera)
        if form.is_valid():
            form.save()
            messages.success(request, 'Carrera actualizada exitosamente.')
            return redirect('ver_carreras')
    else:
        form = CarreraForm(instance=carrera)
    return render(request, 'carreras/actualizar_carrera.html', {'form': form, 'carrera': carrera})

def borrar_carrera(request, id):
    carrera = get_object_or_404(Carrera, id=id)
    if request.method == 'POST':
        carrera.delete()
        messages.success(request, 'Carrera eliminada exitosamente.')
        return redirect('ver_carreras')
    return render(request, 'carreras/borrar_carrera.html', {'carrera': carrera})

def detalle_carrera(request, id):
    carrera = get_object_or_404(Carrera, id=id)
    modulos = carrera.modulos.all().order_by('orden')
    return render(request, 'carreras/detalle_carrera.html', {
        'carrera': carrera,
        'modulos': modulos
    })

def contacto(request):
    if request.method == 'POST':
        form = ContactoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Mensaje enviado exitosamente. Nos pondremos en contacto contigo pronto.')
            return redirect('inicio')
    else:
        form = ContactoForm()
    return render(request, 'contacto.html', {'form': form})