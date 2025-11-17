from django.db import models
from usuarios.models import Usuario, PerfilPadre
from psicologos.models import Psicologo

class Cita(models.Model):
    ESTADOS_CITA = [
        ('pendiente', 'Pendiente'),
        ('confirmada', 'Confirmada'),
        ('completada', 'Completada'),
        ('cancelada', 'Cancelada'),
    ]
    
    padre = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='citas_padre')
    psicologo = models.ForeignKey(Psicologo, on_delete=models.CASCADE, related_name='citas_psicologo')
    perfil_niño = models.ForeignKey(PerfilPadre, on_delete=models.CASCADE, related_name='citas_niño')
    fecha_cita = models.DateTimeField()
    duracion = models.IntegerField(default=60, help_text="Duración en minutos")
    estado = models.CharField(max_length=20, choices=ESTADOS_CITA, default='pendiente')
    motivo_consulta = models.TextField()
    notas_psicologo = models.TextField(blank=True, null=True)
    recordatorio_enviado = models.BooleanField(default=False)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-fecha_cita']
    
    def __str__(self):
        return f"Cita {self.id} - {self.padre.username} con {self.psicologo.usuario.username}"