from django.db import models
class Installation(models.Model):
    claimed = models.BooleanField(default=False)
    name = models.CharField(max_length=100, default="Sponsor Proof")
