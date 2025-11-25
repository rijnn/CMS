"""collegeManagement URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from myapp import views

urlpatterns = [
    path('', views.login_get),
    path('login_post/', views.login_post),
    path('change_password/', views.change_password),
    path('admin_home/', views.admin_home),

    path('add_fee/', views.add_fee),
    path('add_fee_post/', views.add_fee_post),
    path('view_fee/', views.view_fee),
    path('edit_fee/<id>', views.edit_fee),
    path('edit_fee_post/', views.edit_fee_post),

    path('add_notification/', views.add_notification),
    path('add_notification_post/', views.add_notification_post),
    path('view_notification/', views.view_notification),

    path('add_timetable/', views.add_timetable),
    path('add_timetable_post/', views.add_timetable_post),
    path('edit_timetable/<id>', views.edit_timetable),
    path('edit_timetable_post/', views.edit_timetable_post),
    path('view_timetable/', views.view_timetable),

    path('view_complaint/', views.view_complaint),
    path('view_feedback/', views.view_feedback),

    path('view_exam/', views.view_exam),
    path('delete_exam/', views.delete_exam),

    path('view_subjectallocation/', views.view_subjectallocation),
    path('delete_subjectallocation/', views.delete_subjectallocation),

    path('add_department_post/', views.add_department_post),
    path('add_department/', views.add_department),
    path('view_department/', views.view_department),
    path('edit_department_post/', views.edit_department_post),
    path('edit_department/<id>', views.edit_department),
    path('delete_department/<id>', views.delete_department),

    path('add_course_post/', views.add_course_post),
    path('add_course/', views.add_course),
    path('view_course/', views.view_course),
    path('edit_course/<id>', views.edit_course),
    path('edit_course_post/', views.edit_course_post),
    path('delete_course/<id>', views.delete_course),

    path('add_subject_post/', views.add_subject_post),
    path('add_subject/', views.add_subject),
    path('view_subject/', views.view_subject),
    path('delete_subject/<id>', views.delete_subject),
    path('edit_subject/<id>', views.edit_subject),
    path('edit_subject_post/', views.edit_subject_post),

    path('add_teacher/', views.add_teacher),
    path('add_teacher_post/', views.add_teacher_post),
    path('edit_teacher_post/', views.edit_teacher_post),
    path('edit_teacher/<id>', views.edit_teacher),
    path('view_teacher/', views.view_teacher),
    path('delete_teacher/<id>', views.delete_teacher),

    path('view_student/', views.view_student),
    path('add_student/', views.add_student),
    path('add_student_post/', views.add_student_post),
    path('edit_student/<id>', views.edit_student),
    path('edit_student_post/', views.edit_student_post),
    path('delete_student/<id>', views.delete_student),

    path('add_library/', views.add_library),
    path('add_library_post/', views.add_library_post),
    path('view_library/', views.view_library),
    path('edit_library/<id>', views.edit_library),
    path('edit_library_post/', views.edit_library_post),
    path('delete_library/<id>', views.delete_library),

]
