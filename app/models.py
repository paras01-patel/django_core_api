from django.db import models

# Create your models here.

class Student(models.Model):
    name=models.CharField(max_length=50)
    age=models.IntegerField(null=True)
    contact=models.IntegerField()
    city=models.CharField(max_length=30)
    
    
class Employee(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField(max_length=50)
    contact=models.IntegerField()
    age=models.IntegerField(null=True)
    
    def __str__(self):
        return self.name
    
    
