from django.db import models


class Student(models.Model):
    std_number = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    age = models.IntegerField(default=18)
    phone = models.CharField(max_length=15)
    address = models.CharField(null=True, blank=True)
    is_married = models.BooleanField(default=False)
