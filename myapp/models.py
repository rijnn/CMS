from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class Department(models.Model):
    name=models.CharField(max_length=100)

class Course(models.Model):
    course_name=models.CharField(max_length=100)
    semester=models.CharField(max_length=50)
    DEPARTMENT=models.ForeignKey(Department, on_delete=models.CASCADE)

class Subject(models.Model):
    subject_name=models.CharField(max_length=100)
    semester=models.CharField(max_length=100)
    COURSE=models.ForeignKey(Course, on_delete=models.CASCADE)

class Teacher(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    dob=models.DateField()
    place=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    state=models.CharField(max_length=100)
    pin=models.CharField(max_length=100)
    photo=models.CharField(max_length=1000)
    COURSE=models.ForeignKey(Course, on_delete=models.CASCADE)
    AUTHUSER=models.OneToOneField(User, on_delete=models.CASCADE)

class Student(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    parent_name=models.CharField(max_length=100)
    parent_phone=models.CharField(max_length=100)
    parent_email=models.CharField(max_length=100)
    dob=models.DateField()
    place=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    state=models.CharField(max_length=100)
    pin=models.CharField(max_length=100)
    photo=models.CharField(max_length=1000)
    COURSE=models.ForeignKey(Course, on_delete=models.CASCADE)
    AUTHUSERSTUDENT=models.OneToOneField(User, on_delete=models.CASCADE,related_name='student')
    AUTHUSERPARENT=models.OneToOneField(User, on_delete=models.CASCADE, related_name='parent')

class Library(models.Model):
    AUTHUSER = models.OneToOneField(User, on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    photo = models.CharField(max_length=1000)
    state = models.CharField(max_length=100)
    pin = models.CharField(max_length=100)
    gender = models.CharField(max_length=100)
    dob = models.DateField()

class SubjectAllocation(models.Model):
    TEACHER=models.ForeignKey(Teacher, on_delete=models.CASCADE)
    SUBJECT=models.ForeignKey(Subject, on_delete=models.CASCADE)

class Examschedule(models.Model):
    date=models.DateField()
    SUBJECT=models.ForeignKey(Subject, on_delete=models.CASCADE)


class Complaint(models.Model):
    date=models.DateField()
    complaint=models.CharField(max_length=1000)
    AUTHUSER = models.ForeignKey(User, on_delete=models.CASCADE)
    reply=models.CharField(max_length=1000)
    status=models.CharField(max_length=100)

class Feedback(models.Model):
    date=models.DateField()
    feedback=models.CharField(max_length=1000)
    STUDENT=models.ForeignKey(Student, on_delete=models.CASCADE)

class Timetable(models.Model):
    day=models.DateField()
    hour=models.CharField(max_length=100)
    SUBJECT=models.ForeignKey(Subject, on_delete=models.CASCADE)

class Attendence(models.Model):
    STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)
    date = models.DateField()
    SUBJECTALLOCATION=models.ForeignKey(SubjectAllocation, on_delete=models.CASCADE)
    status=models.CharField(max_length=100)

class Assignment(models.Model):
    date=models.DateField()
    submission_date=models.DateField()
    description=models.CharField(max_length=1000)
    SUBJECTALLOCATION = models.ForeignKey(SubjectAllocation, on_delete=models.CASCADE)

class Fee(models.Model):
    COURSE=models.ForeignKey(Course, on_delete=models.CASCADE)
    semester=models.CharField(max_length=100)
    amount=models.CharField(max_length=1000)

class Exam(models.Model):
    date=models.DateField()
    SUBJECTALLOCATION = models.ForeignKey(SubjectAllocation, on_delete=models.CASCADE)
    title=models.CharField(max_length=1000)
    description = models.CharField(max_length=1000)

class Mark(models.Model):
    EXAM=models.ForeignKey(Exam, on_delete=models.CASCADE)
    SUBJECTALLOCATION = models.ForeignKey(SubjectAllocation, on_delete=models.CASCADE)
    STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)
    mark=models.CharField(max_length=100)

class Chat(models.Model):
    date=models.DateField()
    messege=models.CharField(max_length=1000)
    FROMID = models.ForeignKey(User, on_delete=models.CASCADE,related_name='from_id')
    TOID = models.ForeignKey(User, on_delete=models.CASCADE,related_name='to_id')

class Notification(models.Model):
    date=models.DateField()
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
