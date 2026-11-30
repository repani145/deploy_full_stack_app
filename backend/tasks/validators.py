# validators.py
from django.core.exceptions import ValidationError


def validate_task_title(value):
    if len(value) < 2:
        raise ValidationError("Task title must be at least 2 characters long.")
    if len(value) > 100:
        raise ValidationError("Task title must be no more than 100 characters long.")
