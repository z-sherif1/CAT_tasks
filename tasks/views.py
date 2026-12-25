from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status

from .models import Task
from .serializers import TaskSerializer
# Create your views here.

class TaskListCreateAPIView(APIView):
    def get(self, request):
        status_filter = request.query_params.get('status')
        tasks = Task.objects.all()

        if status_filter is not None:
            if status_filter not in ['pending', 'completed']:
                return Response(
                    {"error": "Invalid Status"},
                    status=status.HTTP_400_BAD_REQUEST
                )
            tasks = tasks.filter(status=status_filter)

        if not tasks:
            return Response(
                {"message":"No Tasks Yet"},
                status=status.HTTP_200_OK
            )
        
        serializer = TaskSerializer(tasks, many=True)
        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    def post(self, request):
        serializer = TaskSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            {
                "message": "Task Created successfully",
                "task": serializer.data               
            },
            status=status.HTTP_201_CREATED
        )

class TaskDetailView(APIView):
    def delete(self,request,pk):
        try:
            task = Task.objects.get(pk=pk)
        except Task.DoesNotExist:
            return Response(
                {"error": "Task Not FOund"},
                status=status.HTTP_404_NOT_FOUND
            )

        task.delete()
        return Response(
            status=status.HTTP_204_NO_CONTENT
        )
