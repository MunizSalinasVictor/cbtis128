# Sistema de Oferta Académica - CBTIS 128

Sistema web para la gestión de la oferta académica del CBTIS 128.

## Características

- Gestión de carreras técnicas
- Módulos por carrera
- Formulario de contacto
- Panel de administración
- Diseño responsive

## Instalación

1. Clonar el repositorio
2. Crear entorno virtual: `python -m venv .venv`
3. Activar entorno virtual
4. Instalar dependencias: `pip install -r requirements.txt`
5. Ejecutar migraciones: `python manage.py migrate`
6. Crear superusuario: `python manage.py createsuperuser`
7. Ejecutar servidor: `python manage.py runserver 8032`

## Despliegue

El proyecto está configurado para desplegar en Railway.