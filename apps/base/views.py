from rest_framework import viewsets
from apps.base.models import Task
from apps.base.serializers import TaskSerializer
# Create your views here.


class TaskView(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer