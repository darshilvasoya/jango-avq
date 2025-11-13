from django.contrib import admin
from .models import Student, StudentProfile, Course, Enrollment, Teacher, Marks,Subject

# Register your models here.
admin.site.register(Student)
admin.site.register(StudentProfile)
admin.site.register(Course)
admin.site.register(Enrollment)
admin.site.register(Teacher)
admin.site.register(Subject)
admin.site.register(Marks)
