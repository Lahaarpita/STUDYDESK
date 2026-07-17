from django.shortcuts import render,redirect
from adminview.models import Course
from .models import *
from django.db.models import Q

# Create your views here.

def teacherhome(request):
    sort = request.GET.get('sort')
    teachers = Teacher.objects.all()
    if 'search' in request.GET:
        query =request.GET.get('search')
        teachers=teachers.filter(Q(teacher_name__icontains = query))
        
    if sort:
        teachers = teachers.order_by(sort)
    return render(request,'teacherhome.html',{'teachers':teachers})

def addteacher(request):
    courses = Course.objects.all()
    if request.method=='POST':
        Teacher.objects.create(
            teacher_name=request.POST['teacher_name'],
            teacher_email=request.POST['teacher_email'],
            teacher_experience = request.POST['teacher_experience'],
            teacher_course_id=request.POST['teacher_course'],
            teacher_age=request.POST['teacher_age'],
            teacher_phone=request.POST['teacher_phone'],
            teacher_joining_date=request.POST['teacher_joining_date']
        )
        return redirect(teacherhome)
    return render(request, 'addteachers.html',{'courses':courses})

def updateteachers(request,id):
    courses = Course.objects.all()
    teacher_data =Teacher.objects.get(id=id)
    
    if request.method == 'POST':
        teacher_data.name=request.POST['name']
        teacher_data.email=request.POST['email']
        teacher_data.experience=request.POST['experience']
        teacher_data.course_id=request.POST['teacher_course']
        teacher_data.age=request.POST['teacher_age']
        teacher_data.phone=request.POST['teacher_phone']
        teacher_data.admissiondate=request.POST['admission_date']
        
        teacher_data.save()
        return redirect('teacherhome')
    return render(request,'updateteachers.html',{'teacher':teacher_data,'courses':courses})

def deleteTeacher(request,id):
    teacher_data = Teacher.objects.get(id=id)
    teacher_data.delete()
    return redirect('teacherhome')
   