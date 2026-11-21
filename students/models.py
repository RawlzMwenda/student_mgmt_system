from django.db import models


class Student(models.Model):
    registration_number = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    date_of_birth = models.DateField()
    admission_date = models.DateField()
    is_active = models.BooleanField(default=True)

    department = models.ForeignKey(
        'academics.Department',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='students'
    )

    courses = models.ManyToManyField(
        'academics.Course',
        blank=True,
        related_name='students'
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
class StudentProfile(models.Model):
    user = models.OneToOneField(
    'auth.User',
    on_delete=models.CASCADE,
    null=True,
    blank=True,
    related_name='student_profile'
)
    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    emergency_contact = models.CharField(max_length=20)
    national_id_or_passport = models.CharField(max_length=50)
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"Profile of {self.student}"