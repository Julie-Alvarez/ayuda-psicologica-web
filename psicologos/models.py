from django.db import models
from usuarios.models import Usuario

class Psicologo(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE, related_name='perfil_psicologo')
    especialidad = models.CharField(max_length=100)
    cedula_profesional = models.CharField(max_length=20, unique=True)
    experiencia = models.IntegerField(help_text="Años de experiencia")
    biografia = models.TextField(blank=True, null=True)
    precio_consulta = models.DecimalField(max_digits=8, decimal_places=2)
    activo = models.BooleanField(default=True)
    
    def __str__(self):
        return f"Dr. {self.usuario.get_full_name()} - {self.especialidad}"

class HorarioTrabajo(models.Model):
    DIAS_SEMANA = [
        (1, 'Lunes'),
        (2, 'Martes'),
        (3, 'Miércoles'),
        (4, 'Jueves'),
        (5, 'Viernes'),
        (6, 'Sábado'),
        (7, 'Domingo'),
    ]
    
    psicologo = models.ForeignKey(Psicologo, on_delete=models.CASCADE, related_name='horarios')
    dia_semana = models.IntegerField(choices=DIAS_SEMANA)
    hora_inicio = models.TimeField()
    hora_fin = models.TimeField()
    
    class Meta:
        unique_together = ['psicologo', 'dia_semana']
    
    def __str__(self):
        return f"{self.psicologo} - {self.get_dia_semana_display()}: {self.hora_inicio} - {self.hora_fin}"