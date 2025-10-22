from django.db import models
from django.conf import settings


class Property(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    rent = models.DecimalField(max_digits=10, decimal_places=2)
    location = models.CharField(max_length=200)
    image = models.ImageField(upload_to='properties/')
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.title} - {self.location}"

    class Meta:
        verbose_name_plural = "Properties"