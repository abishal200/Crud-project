
from django.urls import path
from . import views

urlpatterns = [
    # READ - Display all students
    path('', views.student_list, name='student_list'),

    # CREATE - Add a new student
    path('create/', views.student_create, name='student_create'),

    # UPDATE - Edit student details
    path(
        'update/<int:id>/',
        views.student_update,
        name='student_update'
    ),

    # DELETE - Delete a student
    path(
        'delete/<int:id>/',
        views.student_delete,
        name='student_delete'
    ),
]
