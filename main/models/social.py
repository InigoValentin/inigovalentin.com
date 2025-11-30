from django.db import models

class Social(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=32, unique=True)
    description = models.CharField(max_length=100)
    icon = models.FileField(upload_to="icons/social/", blank=True)
    url = models.CharField()
    priority = models.IntegerField()