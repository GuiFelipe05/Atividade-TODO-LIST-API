from rest_framework import serializers
from .models import Task, Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class TaskSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'priority', 'is_done', 'created_at', 'updated_at', 'category', 'category_name']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_priority(self, value):
        if value == 'HIGH':
            tarefas_high_nao_concluidas = Task.objects.filter(
                priority='HIGH',
                is_done=False
            ).count()
            
            if tarefas_high_nao_concluidas >= 3:
                raise serializers.ValidationError(
                    'Não é possível criar mais tarefas com prioridade "Alta". '
                    'Já existem 3 tarefas de alta prioridade não concluídas.'
                )
        return value