from django.db import models

# Create your models here.
class WebhookLog(models.Model):
    source = models.CharField(max_length=100)
    payload = models.JSONField()
    received_at = models.DateTimeField(auto_now_add=True)
    processed = models.BooleanField(default=False)

    def __str__(self):
        return f"Webhook from {self.source} at {self.received_at}"
