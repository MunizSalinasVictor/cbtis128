import os
import django
import sys

# Agregar el directorio del proyecto al path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_OfertaAcademica.settings')
django.setup()

from app_OfertaAcademica.models import Carrera, Modulo

def crear_carreras_ejemplo():
    """Crear carreras de ejemplo para el sistema"""
    
    carreras_data = [
        {
            'titulo': 'Programación',
            'area': 'tecnologica',
            'descripcion': 'Formación en desarrollo de software y aplicaciones web.',
            'objetivo': 'Capacitar técnicos en programación con habilidades en múltiples lenguajes.',
            'estructura': '6 semestres con módulos teórico-prácticos.',
            'formacion_profesional': 'Desarrollador full-stack, programador web, analista de sistemas.',
            'activa': True
        },
        {
            'titulo': 'Soporte de Equipo de Cómputo',
            'area': 'tecnologica', 
            'descripcion': 'Mantenimiento y reparación de equipos de cómputo.',
            'objetivo': 'Formar técnicos en soporte y mantenimiento de hardware.',
            'estructura': '6 semestres con laboratorios especializados.',
            'formacion_profesional': 'Técnico en soporte IT, mantenimiento de equipos.',
            'activa': True
        },
        {
            'titulo': 'Inteligencia Artificial',
            'area': 'tecnologica',
            'descripcion': 'Especialización en IA, machine learning y data science.',
            'objetivo': 'Preparar expertos en tecnologías de inteligencia artificial.',
            'estructura': '6 semestres con proyectos de IA aplicada.',
            'formacion_profesional': 'Especialista en IA, data scientist, machine learning engineer.',
            'activa': True
        },
        {
            'titulo': 'Electrónica',
            'area': 'tecnologica',
            'descripcion': 'Diseño y mantenimiento de sistemas electrónicos.',
            'objetivo': 'Formar técnicos en electrónica y sistemas embebidos.',
            'estructura': '6 semestres con laboratorios de electrónica.',
            'formacion_profesional': 'Técnico en electrónica, mantenimiento industrial.',
            'activa': True
        },
        {
            'titulo': 'Laboratorista Químico',
            'area': 'quimica',
            'descripcion': 'Análisis químicos y control de calidad en laboratorios.',
            'objetivo': 'Capacitar en técnicas de análisis químico y laboratorio.',
            'estructura': '6 semestres con prácticas en laboratorio químico.',
            'formacion_profesional': 'Laboratorista químico, técnico en control de calidad.',
            'activa': True
        },
        {
            'titulo': 'Gericultura',
            'area': 'salud', 
            'descripcion': 'Cuidado especializado para adultos mayores.',
            'objetivo': 'Formar profesionales en el cuidado geriátrico.',
            'estructura': '6 semestres con prácticas en centros geriátricos.',
            'formacion_profesional': 'Cuidador geriátrico, asistente en gerontología.',
            'activa': True
        },
        {
            'titulo': 'Administración de Recursos Humanos',
            'area': 'administrativa',
            'descripcion': 'Gestión del capital humano en organizaciones.',
            'objetivo': 'Formar administradores especializados en recursos humanos.',
            'estructura': '6 semestres con enfoque en gestión administrativa.',
            'formacion_profesional': 'Asistente en RH, reclutador, administrador de personal.',
            'activa': True
        }
    ]
    
    for carrera_info in carreras_data:
        carrera, created = Carrera.objects.get_or_create(
            titulo=carrera_info['titulo'],
            defaults=carrera_info
        )
        if created:
            print(f'Carrera creada: {carrera.titulo}')
        else:
            print(f'Carrera ya existe: {carrera.titulo}')

if __name__ == '__main__':
    crear_carreras_ejemplo()
    print("Datos de ejemplo creados exitosamente!")