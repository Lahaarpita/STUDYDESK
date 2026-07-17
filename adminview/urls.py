from django.urls import path
from .views import *
from teacher.views import *

urlpatterns = [
    path('studenthome/',studenthome,name='studenthome'),
    path('addcourse/',addCourse,name='addCourse'),
    path('addStudent/',addStudent,name='addStudents'),
    path('updateStudent/<int:id>/',updateStudent,name='updateStudent'),
    path('deleteStudent/<int:id>/',deleteStudent,name='deleteStudent'),
    path('addteachers/',addteacher,name='addteachers'),
    path('updateTeachers/<int:id>/',updateteachers,name='updateTeachers'),
    path('deleteTeacher/<int:id>/',deleteTeacher,name='deleteTeachers'),
    path('teacherhome/',teacherhome,name='teacherhome'),
    path('',adminHome,name='adminHome'),
    path('about/',about,name="about")

]
