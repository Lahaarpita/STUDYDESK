from django.shortcuts import render,redirect
from django.db.models import Q,Count
from .models import *
from teacher.models import Teacher

# Create your views here.
def studenthome(request):
    sort = request.GET.get('sort')
    students = Student.objects.all()
    if 'search' in request.GET:
        query =request.GET.get('search')
        students=students.filter(Q(name__icontains = query)| Q(rollno__icontains = query))
        
    if sort:
        students = students.order_by(sort)
    return render(request,'studenthome.html',{'students':students})

def addCourse(request):
    if request.method=='POST':
        Course.objects.create(
          course_name= request.POST['course_name']
        )
        return redirect('addStudents')
    return render(request,'addcourse.html')

def addStudent(request):
    courses = Course.objects.all()
    if request.method=='POST':
        Student.objects.create(
            name=request.POST['name'],
            rollno=request.POST['rollno'],
            course_id = request.POST['course'],
            email=request.POST['email'],
            phoneno=request.POST['phoneno'],
            admissiondate=request.POST['admission_date']
        )
        return redirect(studenthome)
    return render(request, 'addstudents.html',{'courses':courses})

def updateStudent(request,id):
    courses = Course.objects.all()
    student_data =Student.objects.get(id=id)
    
    if request.method == 'POST':
        student_data.name=request.POST['name']
        student_data.rollno=request.POST['rollno']
        student_data.course_id=request.POST['course']
        student_data.email=request.POST['email']
        student_data.phoneno=request.POST['phoneno']
        student_data.admissiondate=request.POST['admission_date']
        
        student_data.save()
        return redirect('studenthome')
    return render(request,'updatestudents.html',{'student':student_data,'courses':courses})

def deleteStudent(request,id):
    Student_data = Student.objects.get(id=id)
    Student_data.delete()
    return redirect('studenthome')

def adminHome(request):
    context = {
        'students':Student.objects.all(),
        'teachers':Teacher.objects.all(),
        'courses':Course.objects.all(),
        'new_students' : Student.objects.order_by('-id')[:5],
        'recent_teachers':Teacher.objects.order_by('-teacher_joining_date')[:5],
        'total_students':Student.objects.count(),
        'total_teachers':Teacher.objects.count(),
        'total_courses':Course.objects.count(),
        'course_overview':Course.objects.annotate(
            total_students=Count('student'),
            total_teachers=Count('teacher')
        )
    }
    return render(request,'adminHome.html',context)

def about(request):
    return render(request,'About.html')