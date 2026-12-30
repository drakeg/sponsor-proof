from django.db import models
class Installation(models.Model):
    claimed = models.BooleanField(default=False)
    name = models.CharField(max_length=100, default="Sponsor Proof")

class AuditEvent(models.Model):
    actor = models.CharField(max_length=150)
    action = models.CharField(max_length=250)
    created = models.DateTimeField(auto_now_add=True)
