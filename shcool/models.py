from django.db import models

# Create your models here.
from django.db import models

class Student(models.Model):
    full_name = models.CharField(max_length=100)
    age = models.IntegerField()
    grade = models.FloatField()

    def __str__(self):
        return self.full_name


