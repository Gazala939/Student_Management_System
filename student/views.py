from django.shortcuts import render, redirect
from .models import Student

# Create your views here.
def add_students(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        course = request.POST.get('course')

        print("Name =",name)
        print("Age =",age)
        print('Course =',course)

        Student.objects.create(
            name=name,
            age=age,
            course=course,
        )
    return render(request,'add_students.html')

def student_list(request):
    students = Student.objects.all()
    print(students)
    return render(request,'students_list.html',{'students':students})


def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('/students')

def update_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == 'POST':

        student.name = request.POST.get('name')
        student.age = request.POST.get('age')
        student.course = request.POST.get('course')

        student.save()

        return redirect('/students/')

    return render(
        request,
        'update_students.html',
        {'student': student}
    )