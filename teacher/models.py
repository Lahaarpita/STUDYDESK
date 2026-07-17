from django.db import models
from adminview.models import Course

# Create your models here.

class Teacher(models.Model):
    teacher_name =models.CharField(max_length=50)
    teacher_email = models.EmailField()
    teacher_experience = models.IntegerField()
    teacher_course = models.ForeignKey(Course,on_delete=models.CASCADE)
    teacher_age = models.CharField(max_length=10)
    teacher_phone = models.CharField(max_length=10)
    teacher_joining_date = models.DateField()
    
