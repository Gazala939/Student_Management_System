from django.urls import path
from student.views import add_students, student_list,delete_student,update_student

urlpatterns = [
    # path('',greet),
    path('add/',add_students),
    path('students/', student_list),
    path('delete/<int:id>/',delete_student),
    path('update/<int:id>/',update_student)

]
