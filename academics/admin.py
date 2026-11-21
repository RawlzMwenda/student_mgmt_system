
from django.contrib import admin
from .models import Department, Course


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'head_of_department'
    )

    search_fields = (
        'name',
        'head_of_department'
    )


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):

    list_display = (
        'code',
        'title',
        'department'
    )

    search_fields = (
        'code',
        'title'
    )

    list_filter = (
        'department',
    )
