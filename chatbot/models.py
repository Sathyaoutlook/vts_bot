from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField()
    duration = models.CharField(max_length=100)
    fees = models.CharField(max_length=100)
    syllabus = models.TextField()
    timing = models.CharField(max_length=255)
    instructor = models.CharField(max_length=255, blank=True)
    prerequisites = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']


class Communication(models.Model):
    """Admin-controlled messages for user communication"""
    trigger_keyword = models.CharField(max_length=255, help_text="Keyword to trigger this message")
    message = models.TextField(help_text="Message to send to users")
    message_type = models.CharField(
        max_length=20,
        choices=[
            ('greeting', 'Greeting'),
            ('help', 'Help Message'),
            ('announcement', 'Announcement'),
            ('custom', 'Custom')
        ],
        default='custom'
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.trigger_keyword} - {self.message_type}"

    class Meta:
        ordering = ['-created_at']
