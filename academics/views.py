from django.shortcuts import render, get_object_or_404
from .models import Department


def department_detail(request, pk):
    department = get_object_or_404(Department, pk=pk)

    return render(request, 'academics/department_detail.html', {
        'department': department
    })