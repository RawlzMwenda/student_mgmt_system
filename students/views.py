from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Student
from .forms import StudentForm


def home(request):
    total_students = Student.objects.count()
    active_students = Student.objects.filter(is_active=True).count()

    context = {
        'total_students': total_students,
        'active_students': active_students
    }

    return render(request, 'home.html', context)


def student_list(request):
    students = Student.objects.all()

    return render(request, 'students/student_list.html', {
        'students': students
    })


def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Student registered successfully.')
            return redirect('students:list')
    else:
        form = StudentForm()

    return render(request, 'students/student_form.html', {
        'form': form
    })


def student_detail(request, pk):
    student = get_object_or_404(
        Student.objects.select_related(
            'department',
            'profile'
        ).prefetch_related('courses'),
        pk=pk
    )

    return render(request, 'students/student_detail.html', {
        'student': student
    })

def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            messages.success(request, 'Student details updated successfully.')
            return redirect('students:detail', pk=student.pk)
    else:
        form = StudentForm(instance=student)

    return render(request, 'students/student_form.html', {
        'form': form,
        'student': student
    })


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully.')
        return redirect('students:list')

    return render(request, 'students/student_confirm_delete.html', {
        'student': student
    })


def custom_404(request, exception):
    return render(request, '404.html', status=404)