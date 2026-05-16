from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from datetime import timedelta
from .models import Task
from .serializers import TaskSerializer

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

    @action(detail=False, methods=['get'])
    def atrasadas(self, request):
        data_limite = timezone.now() - timedelta(days=7)
        tarefas_atrasadas = Task.objects.filter(
            is_done=False,
            created_at__lt=data_limite
        )
        serializer = self.get_serializer(tarefas_atrasadas, many=True)
        return Response(serializer.data)