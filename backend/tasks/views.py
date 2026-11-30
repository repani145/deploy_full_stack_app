from .models import Task
from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializer import TaskSerializer,NewTaskSerializer
from django.http import JsonResponse
from .validators import validate_task_title
from django.core.exceptions import ValidationError

# Create your views here.
class HelloWorldView(APIView):
    def get(self, request):
        return Response({"message": "Hello, World!"})

class TaskListCreateView(APIView):
    def get(self, request):
        context = {
            "success":1,
            "message":"Task List",
            "data":[]
        }
        try:

            tasks = Task.objects.all()
            serializer = TaskSerializer(tasks, many=True)
            context["data"] = serializer.data
            return Response(context)
        except Exception as e:
            context["success"] = 0
            context["message"] = str(e)
            return Response(context, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def post(self, request):
        '''Create a new task with validation for the title length.
            sample request data:
            {
                "title": "Sample Task",
                "description": "This is a sample task.",
                "completed": false
            }
        '''
        context = {
            "success":1,
            "message":"Task Created",
            "data":{}
        }

        serializer = NewTaskSerializer(data=request.data)
        if serializer.is_valid():
            # Validate the title using the custom validator
            try:
                validate_task_title(serializer.validated_data['title'])
            except ValidationError as e:
                context["success"] = 0
                context["message"] = str(e)
                return Response(context, status=status.HTTP_400_BAD_REQUEST)

            task = serializer.save()
            task_serializer = TaskSerializer(task)
            context["data"] = task_serializer.data
            return Response(context, status=status.HTTP_201_CREATED)
        
        context["success"] = 0
        context["message"] = handle_serializer_errors(serializer)
        return Response(context, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        '''Update an existing task with validation for the title length.
            sample request data:
            {
                "title": "Updated Task",
                "description": "This is an updated task.",
                "completed": true
            }
        '''
        context = {
            "success":1,
            "message":"Task Updated",
            "data":{}
        }
        try:
            task = Task.objects.get(pk=pk)
        except Task.DoesNotExist:
            context["success"] = 0
            context["message"] = "Task not found."
            return Response(context, status=status.HTTP_404_NOT_FOUND)
        serializer = NewTaskSerializer(task, data=request.data)
        if serializer.is_valid():
            # Validate the title using the custom validator
            try:
                validate_task_title(serializer.validated_data['title'])
            except ValidationError as e:
                return JsonResponse({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
            task = serializer.save()
            task_serializer = TaskSerializer(task)
            context["data"] = task_serializer.data
            return Response(context, status=status.HTTP_200_OK)
        context["success"] = 0
        context["message"] = "Invalid data provided."
        return Response(context, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        context = {
            "success":1,
            "message":"Task Deleted",
            "data":{}
        }
        try:
            task = Task.objects.get(pk=pk)
        except Task.DoesNotExist:
            context["success"] = 0
            context["message"] = "Task not found."
            return Response(context, status=status.HTTP_404_NOT_FOUND)
        context["data"] = TaskSerializer(task).data
        task.delete()
        return Response(context, status=status.HTTP_200_OK)


def handle_serializer_errors(serializer):
    errors = serializer.errors
    error_messages = []
    for field, field_errors in errors.items():
        for error in field_errors:
            error_messages.append(f"{field}: {error}")
    return error_messages[0] if error_messages else "Unknown error"