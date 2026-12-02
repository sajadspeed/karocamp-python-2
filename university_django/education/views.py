from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def create_student(request):
    return HttpResponse("Create Students.")

def get_student(request):
    return HttpResponse("Get Students.")


def update_student(request):
    return HttpResponse("Update Students.")
