from django.db import models

class ComandoCheatSheet(models.Model):
    CATEGORIAS = [
        ('LINUX', 'Linux / Bash'),
        ('GIT', 'Git / GitHub'),
        ('DJANGO', 'Django / Backend'),
        ('REDES', 'Redes / TCP-IP'),
    ]

    titulo = models.CharField(max_length=100, help_text="Nombre breve del comando")
    comando = models.CharField(max_length=255, help_text="Sintaxis exacta del comando")
    explicacion = models.TextField(help_text="¿Para qué sirve y cuándo usarlo?")
    categoria = models.CharField(max_length=10, choices=CATEGORIAS, default='LINUX')
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.titulo} ({self.categoria})"

class SesionEstudio(models.Model):
    RAMOS = [
        ('BACKEND', 'Programación Back End'),
        ('SO', 'Sistemas Operativos'),
        ('INNOVACION', 'Innovación y Emprendimiento'),
        ('OTRO', 'Autoestudio / Laboratorio Libre'),
    ]

    ramo = models.CharField(max_length=20, choices=RAMOS, default='BACKEND')
    fecha = models.DateField(help_text="Fecha de la sesión")
    duracion_horas = models.DecimalField(
        max_digits=4, 
        decimal_places=2, 
        help_text="Tiempo invertido en horas (ej: 1.5)"
    )
    tema_tratado = models.CharField(max_length=150, help_text="Tema específico estudiado")
    notas = models.TextField(blank=True, null=True, help_text="Observaciones o dudas pendientes")
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_ramo_display()} - {self.fecha} ({self.duracion_horas} hrs)"
