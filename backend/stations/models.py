from django.db import models
class Station(models.Model):
 name=models.CharField(max_length=180)
 address=models.CharField(max_length=255)
 power_kw=models.PositiveIntegerField(default=60)
 price_per_kwh=models.PositiveIntegerField(default=1200)
 is_active=models.BooleanField(default=True)
 created_at=models.DateTimeField(auto_now_add=True)
 def __str__(self): return self.name
