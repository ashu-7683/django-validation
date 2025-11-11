from django.db import models

# Create your models here.
from app.forms import *
class Student(models.Model):
    stname=models.CharField(max_length=100)
    stage=models.IntegerField()
    stemail=models.EmailField()
    
def __str__(self):
    return self.stname