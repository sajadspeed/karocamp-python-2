from django.urls import path

from . import views

urlpatterns = [
    path("students/create/", views.create_student, name="create_student"),
    path("students/get/", views.get_student, name="get_student"),
]
