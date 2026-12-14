
from django.db import models
from django.contrib.auth.models import User
from employees.models import EmployeeProfile
from projects.models import Project


class Task(models.Model):

    PRIORITY_CHOICES = [
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Submitted', 'Submitted'),
        ('Revision Required', 'Revision Required'),
        ('Completed', 'Completed'),
    ]

    title = models.CharField(max_length=200)

    description = models.TextField()

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='tasks'
    )

    assigned_to = models.ForeignKey(
        EmployeeProfile,
        on_delete=models.CASCADE,
        related_name='assigned_tasks'
    )

    assigned_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='created_tasks'
    )

    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default='Medium'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    deadline = models.DateField()

    # Admin Feedback
    admin_feedback = models.TextField(
        blank=True,
        null=True,
        help_text="Feedback provided by admin when requesting task revision."
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
