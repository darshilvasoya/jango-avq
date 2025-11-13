from django.db import models
from django.utils import timezone


class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    dob = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class StudentProfile(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)

    def __str__(self):
        return f"Profile of {self.student.first_name}"


class Course(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Enrollment(models.Model):
    STATUS_CHOICES = (
        ('ACTIVE', 'Active'),
        ('COMPLETED', 'Completed'),
        ('DROPPED', 'Dropped'),
    )
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    date_enrolled = models.DateField(default=timezone.now)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='ACTIVE')

    def __str__(self):
        return f"{self.student} enrolled in {self.course}"


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name


class Subject(models.Model):
    name = models.CharField(max_length=100)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='subjects')
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, related_name='subjects')
    total_marks = models.PositiveIntegerField(default=100)

    def __str__(self):
        return f"{self.name} ({self.course.name})"


class Marks(models.Model):
    MARK_TYPE_CHOICES = (
        ('ASSIGN', 'Assignment'),
        ('QUIZ', 'Quiz'),
        ('EXAM', 'Exam'),
    )

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='marks')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='marks')
    mark_type = models.CharField(max_length=10, choices=MARK_TYPE_CHOICES, default='EXAM')
    marks_obtained = models.DecimalField(max_digits=5, decimal_places=2)
    date_recorded = models.DateField(default=timezone.now)

    class Meta:
        unique_together = ('student', 'subject', 'mark_type')

    def __str__(self):
        return f"{self.student} - {self.subject} ({self.mark_type}): {self.marks_obtained}/{self.subject.total_marks}"
