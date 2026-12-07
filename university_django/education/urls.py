from django.urls import path

from . import views

urlpatterns = [
    path("students/create/", views.create_student, name="create_student"),
    path("students/get/", views.get_student, name="get_student"),
    path("students/update/", views.update_student, name="update_student"),
    path("students/delete/", views.delete_student, name="delete_student"),
]
