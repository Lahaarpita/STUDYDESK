from django.db import models

# Create your models here.
class Course(models.Model):
     course_name=models.CharField(max_length=50)
     
class Department(models.Model):
    department_name=models.CharField(max_length=50)
class Student(models.Model):
    name=models.CharField(max_length=50)
    rollno=models.CharField(max_length=50)
    course=models.ForeignKey(Course,on_delete=models.CASCADE)
    email =models.EmailField()
    phoneno =models.IntegerField()
    admissiondate=models.DateField()
    