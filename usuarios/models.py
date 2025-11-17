from django.contrib.auth.models import AbstractUser
from django.db import models

class Usuario(AbstractUser):
    TIPOS_USUARIO = [
        ('padre', 'Padre/Madre'),
        ('psicologo', 'Psicólogo'),
        ('admin', 'Administrador'),
    ]
    
    tipo_usuario = models.CharField(max_length=20, choices=TIPOS_USUARIO, default='padre')
    telefono = models.CharField(max_length=15, blank=True, null=True)
    fecha_nacimiento = models.DateField(blank=True, null=True)
    direccion = models.TextField(blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.username} - {self.get_tipo_usuario_display()}"

class PerfilPadre(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE, related_name='perfil_padre')
    nombre_niño = models.CharField(max_length=100)
    edad_niño = models.IntegerField()
    diagnostico_niño = models.TextField(blank=True, null=True)
    observaciones = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return f"Padre: {self.usuario.get_full_name()} - Niño: {self.nombre_niño}"