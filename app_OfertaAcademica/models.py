from django.db import models

class Carrera(models.Model):
    AREA_CHOICES = [
        ('administrativa', 'Administrativa'),
        ('tecnologica', 'Tecnológica'),
        ('salud', 'Salud'),
        ('quimica', 'Química'),
    ]
    
    titulo = models.CharField(max_length=100, unique=True)
    area = models.CharField(max_length=20, choices=AREA_CHOICES)
    descripcion = models.TextField()
    objetivo = models.TextField()
    estructura = models.TextField()
    formacion_profesional = models.TextField()
    plan_estudio_pdf = models.FileField(upload_to='planes_estudio/', null=True, blank=True)
    activa = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'carrera'
        verbose_name_plural = 'Carreras'
    
    def __str__(self):
        return self.titulo

class Modulo(models.Model):
    carrera = models.ForeignKey(
        Carrera, 
        on_delete=models.CASCADE,
        related_name='modulos'
    )
    nombre_modulo = models.CharField(max_length=100)
    descripcion = models.TextField()
    duracion_horas = models.IntegerField()
    orden = models.IntegerField()

    class Meta:
        db_table = 'modulo'
        unique_together = ['carrera', 'orden']
    
    def __str__(self):
        return f"{self.carrera.titulo} - {self.nombre_modulo}"

class Contacto(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField()
    telefono = models.CharField(max_length=20)
    carrera_interes = models.ForeignKey(
        Carrera,
        on_delete=models.CASCADE,
        related_name='contactos'
    )
    mensaje = models.TextField()
    fecha_contacto = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'contacto'
        verbose_name_plural = 'Contactos'
    
    def __str__(self):
        return f"{self.nombre} - {self.carrera_interes.titulo}"