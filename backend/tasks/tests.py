from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

from .models import Task


class TaskApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_create_task_returns_created_task(self):
        response = self.client.post(
            reverse('task-list-create'),
            {
                'title': 'Sample Task',
                'description': 'A sample description.',
                'completed': False,
            },
            format='json',
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['title'], 'Sample Task')
        self.assertTrue(Task.objects.filter(pk=response.data['id']).exists())

    def test_update_task_returns_updated_task(self):
        task = Task.objects.create(
            title='Original Task',
            description='Original description.',
            completed=False,
        )
        other_task = Task.objects.create(
            title='Other Task',
            description='Should not change.',
            completed=False,
        )

        response = self.client.put(
            reverse('task-detail', args=[task.pk]),
            {
                'title': 'Updated Task',
                'description': 'Updated description.',
                'completed': True,
            },
            format='json',
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['id'], task.pk)
        self.assertEqual(response.data['title'], 'Updated Task')
        task.refresh_from_db()
        other_task.refresh_from_db()
        self.assertEqual(task.title, 'Updated Task')
        self.assertTrue(task.completed)
        self.assertEqual(other_task.title, 'Other Task')
