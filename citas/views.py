from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from .models import Cita
from .serializers import CitaSerializer, CrearCitaSerializer

class CitaViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.tipo_usuario == 'padre':
            return Cita.objects.filter(padre=user)
        elif user.tipo_usuario == 'psicologo':
            return Cita.objects.filter(psicologo__usuario=user)
        elif user.tipo_usuario == 'admin':
            return Cita.objects.all()
        return Cita.objects.none()
    
    def get_serializer_class(self):
        if self.action == 'create':
            return CrearCitaSerializer
        return CitaSerializer
    
    def perform_create(self, serializer):
        if self.request.user.tipo_usuario == 'padre':
            serializer.save(padre=self.request.user)
        else:
            serializer.save()
    
    @action(detail=True, methods=['post'])
    def confirmar(self, request, pk=None):
        cita = self.get_object()
        if request.user.tipo_usuario in ['psicologo', 'admin']:
            cita.estado = 'confirmada'
            cita.save()
            # Aquí se podría enviar email de confirmación
            return Response({'status': 'Cita confirmada'})
        return Response({'error': 'No autorizado'}, status=status.HTTP_403_FORBIDDEN)
    
    @action(detail=True, methods=['post'])
    def cancelar(self, request, pk=None):
        cita = self.get_object()
        cita.estado = 'cancelada'
        cita.save()
        return Response({'status': 'Cita cancelada'})
    
    @action(detail=False, methods=['get'])
    def proximas(self, request):
        citas = self.get_queryset().filter(
            fecha_cita__gte=timezone.now(),
            estado__in=['pendiente', 'confirmada']
        ).order_by('fecha_cita')
        serializer = self.get_serializer(citas, many=True)
        return Response(serializer.data)