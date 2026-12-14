from django.shortcuts import render
from django.http import HttpResponse
from .models import Student

# Create your views here.


def create_student(request):
    if request.method == "GET":
        return render(request, "create_student.html")

    elif request.method == "POST":
        name = request.POST.get("name")
        std_number = request.POST.get("std_number")
        age = request.POST.get("age")
        phone = request.POST.get("phone")
        address = request.POST.get("address")

        student = Student.objects.create(
            name=name, std_number=std_number, age=age, phone=phone, address=address
        )

        return HttpResponse("Create Students.")


def get_student(request):
    students = Student.objects.all()
    print("*** After all() ***")
    students = students.filter(age__gte=18)
    print("*** After filter() ***")
    students = students[0:2]
    print("*** After limit [] ***")

    response = "<ul>"

    for student in students:
        response += f"<li>{student.name} | <a href='http://127.0.0.1:8000/education/students/delete/?id={student.id}'>Delete</a></li>"

    print("*** After For ***")

    response += "</ul>"

    return HttpResponse(response)


def update_student(request):
    return HttpResponse("Update Students.")


def delete_student(request):
    id_for_delete = request.GET.get("id")

    student = Student.objects.get(id=id_for_delete)

    student.delete()

    return HttpResponse("Delete Students.")
