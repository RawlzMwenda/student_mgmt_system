from django.shortcuts import render
from .models import Student


def home(request):
    total_students = Student.objects.count()
    active_students = Student.objects.filter(is_active=True).count()

    context = {
        'total_students': total_students,
        'active_students': active_students,
    }

    return render(request, 'home.html', context)