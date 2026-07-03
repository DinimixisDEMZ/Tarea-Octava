from rest_framework import viewsets, permissions
from .models import Task
from .serializers import TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
	"""API endpoint (CRUD) de tareas para superusuario."""
	serializer_class = TaskSerializer
	permission_classes = [permissions.IsAuthenticated]

	def get_queryset(self):
		return Task.objects.filter(user=self.request.user).order_by('-id')

	def perform_create(self, serializer):
		serializer.save(user=self.request.user)
