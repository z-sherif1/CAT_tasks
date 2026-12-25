from django.urls import path
from .views import *

urlpatterns = [
    path('tasks/', TaskListCreateAPIView.as_view(), name='task-get-create'),
    path('task/<int:pk>/', TaskDetailView.as_view(), name='task-detail'),
]
