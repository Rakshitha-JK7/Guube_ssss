from django.db import models
from main_page.models import Service

# Create your models here.
class Ticket(models.Model):
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('in_progress', 'In Progress'),
        ('closed', 'Closed'),
    ]
    title = models.CharField(max_length=200)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    service = models.ForeignKey(Service, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
