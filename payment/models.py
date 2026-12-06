# models.py

from django.db import models

class Payment(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    address = models.CharField(max_length=255)
    state = models.CharField(max_length=100)

