
from django.contrib import admin
from .models import Student, StudentProfile


@admin.action(description='Activate selected students')
def activate_students(modeladmin, request, queryset):
    queryset.update(is_active=True)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        'registration_number',
        'first_name',
        'last_name',
        'email',
        'department',
        'is_active'
    )

    search_fields = (
        'registration_number',
        'first_name',
        'last_name',
        'email'
    )

    list_filter = (
        'is_active',
        'department'
    )

    actions = [activate_students]


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):

    list_display = (
        'student',
        'emergency_contact',
        'national_id_or_passport'
    )

    search_fields = (
        'student__first_name',
        'student__last_name',
        'national_id_or_passport'
    )
