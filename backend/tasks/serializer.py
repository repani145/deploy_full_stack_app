# serialiser.py
from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'completed', 'created_at', 'updated_at']
    

class NewTaskSerializer(serializers.ModelSerializer):
    title = serializers.CharField(max_length=255, required=True, error_messages={'required': 'Title is required.'})
    description = serializers.CharField(required=True, error_messages={'blank': 'Description cannot be blank.'})
    completed = serializers.BooleanField(default=False, required=False, error_messages={'invalid': 'Completed must be a boolean value.'})
    class Meta:
        model = Task
        fields = ['title', 'description', 'completed']
