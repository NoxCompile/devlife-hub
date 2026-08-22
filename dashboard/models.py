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