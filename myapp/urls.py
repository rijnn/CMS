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
    path('login_get/', views.login_get),
    path('login_post/', views.login_post),

    path('admin_addfee/', views.admin_addfee),
    path('admin_addlibrarian/', views.admin_addlibrarian),
    path('admin_addnotification/', views.admin_addnotification),
    path('admin_addstudent/', views.admin_addstudent),
    path('admin_addteacher/', views.admin_addteacher),
    path('admin_addtimetable/', views.admin_addtimetable),
    path('admin_changepassword/', views.admin_changepassword),
    path('admin_editfee/', views.admin_editfee),
    path('admin_editlibrarian/', views.admin_editlibrarian),
    path('admin_editstudent/', views.admin_editstudent),
    path('admin_editteacher/', views.admin_editteacher),
    path('admin_edittimetable/', views.admin_edittimetable),
    path('admin_viewcomplaint/', views.admin_viewcomplaint),
    path('admin_viewexam/', views.admin_viewexam),
    path('admin_viewfee/', views.admin_viewfee),
    path('admin_viewfeedback/', views.admin_viewfeedback),
    path('admin_viewlibrarian/', views.admin_viewlibrarian),
    path('admin_viewnotification/', views.admin_viewnotification),
    path('admin_viewsubjectallocation/', views.admin_viewsubjectallocation),
    path('admin_viewteacher/', views.admin_viewteacher),
    path('admin_viewtimetable/', views.admin_viewtimetable),
    path('admin_viewstudent/', views.admin_viewstudent),

]
