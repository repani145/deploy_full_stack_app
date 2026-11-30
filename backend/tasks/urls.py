# urls.py

from django.urls import path
from .views import TaskListCreateView, HelloWorldView

urlpatterns = [
    # here it has pk for put method, but not for get and post methods
    path('tasks/<int:pk>/', TaskListCreateView.as_view(), name='task-detail'),
    path('tasks/', TaskListCreateView.as_view(), name='task-list-create'),
    path('hello/', HelloWorldView.as_view(), name='hello-world'),
    
]