from datetime import datetime
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User, Group
from django.core.files.storage import FileSystemStorage
from django.shortcuts import render, redirect


# Create your views here.
from myapp.models import Teacher, Course, Department, Subject, Student, Library, Timetable, Fee, Notification, Exam, \
    Complaint, Feedback, SubjectAllocation


def admin_home(request):
    return render(request,"admins/adminhome.html")

def login_get(request):
    return render(request, 'login.html')


def login_post(request):
    username = request.POST['username']
    password = request.POST['password']

    user=authenticate(request, username=username, password=password)

    if user is not None:
        login(request,user)
        if user.groups.filter(name="Admin").exists():
            return redirect('/myapp/admin_home/')
        else:
            return redirect('/myapp/login_get/')
    else:
        return redirect('/myapp/login_get/')

    return redirect('/myapp/login_get/')


def change_password(request):
    return render(request, "admins/changepassword.html")

############
def add_student(request):
    c = Course.objects.all()
    return render(request, "admins/addstudent.html", {'c': c})

def add_student_post(request):
    name=request.POST['name']
    email=request.POST['email']
    phone=request.POST['phone']
    gender=request.POST['gender']
    dob=request.POST['dob']
    place=request.POST['place']
    district=request.POST['district']
    state=request.POST['state']
    pin=request.POST['pincode']
    photo=request.FILES['photo']
    course=request.POST['course']
    pname=request.POST['pname']
    pphone=request.POST['pphone']
    pemail=request.POST['pemail']

    fs = FileSystemStorage()
    filename = datetime.now().strftime("%Y%M%D%H%M%S")+".jpg"
    fs.save(filename,photo)
    path = fs.url(filename)

    t = User.objects.create_user(username=email, password=phone)
    t.groups.add(Group.objects.get(name='Student'))
    t.save()

    p = User.objects.create_user(username=pemail, password=pphone)
    p.groups.add(Group.objects.get(name='Parent'))
    p.save()

    s = Student()
    s.name=name
    s.email=email
    s.phone=phone
    s.gender=gender
    s.dob=dob
    s.place=place
    s.district=district
    s.state=state
    s.pin=pin
    s.photo=path
    s.parent_name=pname
    s.parent_emal=pemail
    s.parent_phone=pphone
    s.COURSE_id=course
    s.AUTHUSERSTUDENT=t
    s.AUTHUSERPARENT=p
    s.save()
    return redirect('/myapp/add_student')

def view_student(request):
    s=Student.objects.all()
    return render(request, "admins/viewstudent.html", {'d':s})

def edit_student(request, id):
    c=Course.objects.all()
    s=Student.objects.get(id=id)
    return render(request, "admins/editstudent.html", {'c':c, 's':s})

def edit_student_post(request):
    name = request.POST['name']
    email = request.POST['email']
    phone = request.POST['phone']
    gender = request.POST['gender']
    dob = request.POST['dob']
    place = request.POST['place']
    district = request.POST['district']
    state = request.POST['state']
    pin = request.POST['pincode']
    photo = request.FILES['photo']
    course = request.POST['course']
    pname = request.POST['pname']
    pphone = request.POST['pphone']
    pemail = request.POST['pemail']
    id = request.POST['id']

    fs = FileSystemStorage()
    filename = datetime.now().strftime("%Y%M%D%H%M%S") + ".jpg"
    fs.save(filename, photo)
    path = fs.url(filename)

    s = Student.objects.get(id=id)

    t = s.AUTHUSERSTUDENT
    t.username=email
    t.set_password(phone)
    t.save()




    s.name = name
    s.email = email
    s.phone = phone
    s.gender = gender
    s.dob = dob
    s.place = place
    s.district = district
    s.state = state
    s.pin = pin
    s.photo = path
    s.parent_name = pname
    s.parent_emal = pemail
    s.parent_phone = pphone
    s.COURSE_id = course
    s.AUTHUSERSTUDENT = t
    #s.AUTHUSERPARENT = p
    s.save()

    return redirect('/myapp/view_student/')

def delete_student(request, id):
    Student.objects.get(id=id).delete()
    return redirect('/myapp/view_student/')

############
def add_teacher(request):
    a = Course.objects.all()
    return render(request, "admins/addteacher.html", {'d':a})

def add_teacher_post(request):
    name=request.POST['name']
    email=request.POST['email']
    phone=request.POST['phone']
    gender=request.POST['gender']
    dob=request.POST['dob']
    place=request.POST['place']
    district=request.POST['district']
    state=request.POST['state']
    pin=request.POST['pincode']
    photo=request.FILES['photo']
    course=request.POST['course']


    fs = FileSystemStorage()
    filename = datetime.now().strftime("%Y%M%D%H%M%S")+".jpg"
    fs.save(filename,photo)
    path = fs.url(filename)

    t = User.objects.create_user(username=email, password=phone)
    t.groups.add(Group.objects.get(name='Teacher'))
    t.save()

    s = Teacher()
    s.name=name
    s.email=email
    s.phone=phone
    s.gender=gender
    s.dob=dob
    s.place=place
    s.district=district
    s.state=state
    s.pin=pin
    s.photo=path
    s.COURSE_id=course
    s.AUTHUSER=t
    s.save()
    return redirect('/myapp/add_teacher/')

def view_teacher(request):
    t = Teacher.objects.all()
    return render(request, "admins/viewteacher.html", {'d':t})

def edit_teacher(request, id):
    c=Course.objects.all()
    t=Teacher.objects.get(id=id)
    return render(request, "admins/editteacher.html", {'c':c, 't':t})

def edit_teacher_post(request):
    name=request.POST['name']
    email=request.POST['email']
    phone=request.POST['phone']
    gender=request.POST['gender']
    dob=request.POST['dob']
    place=request.POST['place']
    district=request.POST['district']
    state=request.POST['state']
    pin=request.POST['pincode']
    photo=request.FILES['photo']
    course=request.POST['course']
    id=request.POST['id']

    fs = FileSystemStorage()
    filename = datetime.now().strftime("%Y%M%D%H%M%S")+".jpg"
    fs.save(filename,photo)
    path = fs.url(filename)

    s = Teacher.objects.get(id=id)

    t = s.AUTHUSER
    t.username = email
    t.set_password(phone)
    t.save()


    s.name=name
    s.email=email
    s.phone=phone
    s.gender=gender
    s.dob=dob
    s.place=place
    s.district=district
    s.state=state
    s.pin=pin
    s.photo=path
    s.AUTHUSER=t
    s.COURSE_id=course
    s.save()

    return redirect('/myapp/view_teacher/')

def delete_teacher(request, id):
    Teacher.objects.get(id=id).delete()
    return redirect('/myapp/view_teacher/')

############
def add_course_post(request):
    course=request.POST['course']
    semester=request.POST['sem']
    dept=request.POST['dept']

    c=Course()
    c.course_name=course
    c.semester=semester
    c.DEPARTMENT_id=dept
    c.save()
    return redirect('/myapp/add_course/')

def add_course(request):
    d=Department.objects.all()
    return render(request, "admins/addcourse.html",{'d':d})

def view_course(request):
    c=Course.objects.all()
    return render(request, "admins/viewcourse.html",{'d':c})


def edit_course(request,id):
    d=Department.objects.all()
    c=Course.objects.get(id=id)
    return render(request, "admins/editcourse.html",{'d':d,'c':c})

def edit_course_post(request):
    course=request.POST['course']
    semester=request.POST['sem']
    dept=request.POST['dept']
    id=request.POST['id']

    c=Course.objects.get(id=id)
    c.course_name=course
    c.semester=semester
    c.DEPARTMENT_id=dept
    c.save()
    return redirect('/myapp/view_course/')

def delete_course(request, id):
    Course.objects.get(id=id).delete()
    return redirect("/myapp/view_course/")

############
def add_subject(request):
    d=Course.objects.all()
    return render(request, "admins/addsubject.html",{'d':d})

def add_subject_post(request):
    name=request.POST['name']
    semester=request.POST['sem']
    course=request.POST['course']

    s=Subject()
    s.subject_name=name
    s.semester=semester
    s.COURSE_id=course
    s.save()
    return redirect('/myapp/add_subject/')

def view_subject(request):
    c=Subject.objects.all()
    return render(request, "admins/viewsubject.html",{'d':c})


def edit_subject(request,id):
    d=Course.objects.all()
    c=Subject.objects.get(id=id)
    return render(request, "admins/editsubject.html",{'d':d,'c':c})

def edit_subject_post(request):
    name=request.POST['name']
    semester=request.POST['sem']
    course=request.POST['course']
    i=request.POST['id']

    c=Subject.objects.get(id=id)
    c.subject_name=course
    c.semester=semester
    c.COURSE_id=i
    c.save()
    return redirect('/myapp/view_subject/')

def delete_subject(request, id):
    Subject.objects.get(id=id).delete()
    return redirect("/myapp/view_subject/")

############
def add_department_post(request):
    dept=request.POST['dept']

    a=Department()
    a.name=dept
    a.save()
    return redirect("/myapp/add_department/")

def edit_department(request, id):
    a=Department.objects.get(id=id)
    return render(request, "admins/editdepartment.html", {'data':a})

def edit_department_post(request):
    dept=request.POST['dept']
    id=request.POST['id']

    a=Department.objects.get(id=id)
    a.name=dept
    a.save()
    return redirect("/myapp/view_department/")

def view_department(request):
    a=Department.objects.all()
    return render(request, "admins/viewdepartment.html",{'data':a})

def add_department(request):
    return render(request, "admins/adddepartment.html")

def delete_department(request, id):
    Department.objects.get(id=id).delete()
    return redirect("/myapp/view_department/")
############

def add_library(request):
    return render(request, "admins/addlibrarian.html")

def add_library_post(request):
    name=request.POST['name']
    gender=request.POST['gender']
    dob=request.POST['dob']
    email=request.POST['email']
    phone=request.POST['phone']
    place=request.POST['place']
    state=request.POST['state']
    district=request.POST['district']
    pin=request.POST['pincode']
    photo=request.FILES['photo']

    l=Library()

    fs = FileSystemStorage()
    filename = datetime.now().strftime("%Y%M%D%H%M%S")+".jpg"
    fs.save(filename,photo)
    path = fs.url(filename)

    t = User.objects.create_user(username=email, password=phone)
    t.groups.add(Group.objects.get(name='Library'))
    t.save()

    l.name=name
    l.email=email
    l.phone=phone
    l.place=place
    l.district=district
    l.photo=path
    l.state=state
    l.pin=pin
    l.gender=gender
    l.dob=dob
    l.AUTHUSER=t
    l.save()

    return redirect('/myapp/add_library/')

def view_library(request):
    l=Library.objects.all()
    return render(request, "admins/viewlibrarian.html", {'d':l})

def edit_library(request, id):
    l=Library.objects.get(id=id)
    return render(request, "admins/editlibrarian.html", {'d':l})

def edit_library_post(request):
    name=request.POST['name']
    gender=request.POST['gender']
    dob=request.POST['dob']
    email=request.POST['email']
    phone=request.POST['phone']
    place=request.POST['place']
    state=request.POST['state']
    district=request.POST['district']
    pin=request.POST['pincode']
    photo=request.FILES['photo']
    id=request.POST['id']

    l=Library.objects.get(id=id)

    fs = FileSystemStorage()
    filename = datetime.now().strftime("%Y%M%D%H%M%S")+".jpg"
    fs.save(filename,photo)
    path = fs.url(filename)

    t = l.AUTHUSER
    t.username=email
    t.set_password(phone)
    t.save()

    l.name=name
    l.email=email
    l.phone=phone
    l.place=place
    l.district=district
    l.photo=path
    l.state=state
    l.pin=pin
    l.gender=gender
    l.dob=dob
    l.AUTHUSER=t
    l.save()

    return redirect('/myapp/view_library/')

def delete_library(request, id):
    Library.objects.get(id=id).delete()
    return redirect("/myapp/view_library")

########

def add_timetable(request):
    s=Subject.objects.all()
    return render(request, "admins/addtimetable.html", {'d':s})

def add_timetable_post(request):
    return redirect('/myapp/add_timetable/')

def edit_timetable(request, id):
    s=Subject.objects.all()
    t=Timetable.objects.get(id=id)
    return render(request, "admins/edittimetable.html", {'s':s, 't':t})

def edit_timetable_post(request):
    return redirect('/myapp/edit_timetable')

def view_timetable(request):
    t=Timetable.objects.all()
    return render(request, "admins/viewtimetable.html", {'d':t})

############

def add_fee(request):
    c=Course.objects.all()
    return render(request,"admins/addfee.html", {'d':c})

def add_fee_post(request):
    return redirect('/myapp/add_fee/')

def edit_fee(request, id):
    c=Course.objects.all()
    f=Fee.objects.get(id=id)

    return render(request, "admins/editfee.html", {'c':c, 'f':f})

def edit_fee_post(request):
    return redirect('/myapp/view_fee')

def view_fee(request):
    f=Fee.objects.all()
    return render(request, "admins/viewfee.html", {'d':f})

################

def add_notification(request):
    return render(request, "admins/addnotification.html")

def add_notification_post(request):
    return redirect("/myapp/add_notification")

def view_notification(request):
    n=Notification.objects.all()
    return render(request, "admins/viewnotification.html", {'d':n})

############

def view_exam(request):
    e=Exam.objects.all()
    return render(request, "admins/viewexam.html", {'d':e})

def delete_exam(request, id):
    Exam.objects.get(id=id).delete()
    return redirect('/myapp/view_exam/')

############

def view_subjectallocation(request):
    s=SubjectAllocation.objects.all()
    return render(request, "admins/viewsubjectallocation.html", {'d':s})

def delete_subjectallocation(request, id):
    SubjectAllocation.objects.get(id=id).delete()
    return redirect('/myapp/view_subjectallocation/')

#############

def view_complaint(request):
    c=Complaint.objects.all()
    return render(request, "admins/viewcomplaint.html", {'d':c})

def view_feedback(request):
    f=Feedback.objects.all()
    return render(request, "admins/viewfeedback.html", {'d':f})

###########





