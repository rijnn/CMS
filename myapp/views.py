from django.shortcuts import render

# Create your views here.


def login_get(request):
    return render(request, 'login.html')


def login_post(request):
    usrname = request.POST['username']
    password = request.POST['password']

    return

def admin_addfee(request):
    return render(request,"admins/addfee.html")

def admin_addlibrarian(request):
    return render(request, "admins/addlibrarian.html")

def admin_addnotification(request):
    return render(request, "admins/addnotification.html")

def admin_addstudent(request):
    return render(request, "admins/addstudent.html")

def admin_addteacher(request):
    return render(request, "admins/addteacher.html")

def admin_addtimetable(request):
    return render(request, "admins/addtimetable.html")

def admin_changepassword(request):
    return render(request, "admins/changepassword.html")

def admin_editfee(request):
    return render(request, "admins/editfee.html")

def admin_editlibrarian(request):
    return render(request, "admins/editlibrarian.html")

def admin_editstudent(request):
    return render(request, "admins/editstudent.html")

def admin_editteacher(request):
    return render(request, "admins/editteacher.html")

def admin_edittimetable(request):
    return render(request, "admins/edittimetable.html")

def admin_viewcomplaint(request):
    return render(request, "admins/viewcomplaint.html")

def admin_viewexam(request):
    return render(request, "admins/viewexam.html")

def admin_viewfee(request):
    return render(request, "admins/viewfee.html")

def admin_viewfeedback(request):
    return render(request, "admins/viewfeedback.html")

def admin_viewlibrarian(request):
    return render(request, "admins/viewlibrarian.html")

def admin_viewnotification(request):
    return render(request, "admins/viewnotification.html")

def admin_viewsubjectallocation(request):
    return render(request, "admins/viewsubjectallocation.html")

def admin_viewteacher(request):
    return render(request, "admins/viewteacher.html")

def admin_viewtimetable(request):
    return render(request, "admins/viewtimetable.html")

def admin_viewstudent(request):
    return render(request, "admins/viewstudent.html")