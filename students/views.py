from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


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
        student = Student(
            registration_number=request.POST.get('registration_number'),
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            email=request.POST.get('email'),
            date_of_birth=request.POST.get('date_of_birth'),
            admission_date=request.POST.get('admission_date'),
            is_active=request.POST.get('is_active') == 'on'
        )

        student.save()
        return redirect('students:list')

    return render(request, 'students/student_form.html')


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)

    return render(request, 'students/student_detail.html', {
        'student': student
    })


def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.registration_number = request.POST.get('registration_number')
        student.first_name = request.POST.get('first_name')
        student.last_name = request.POST.get('last_name')
        student.email = request.POST.get('email')
        student.date_of_birth = request.POST.get('date_of_birth')
        student.admission_date = request.POST.get('admission_date')
        student.is_active = request.POST.get('is_active') == 'on'

        student.save()
        return redirect('students:detail', pk=student.pk)

    return render(request, 'students/student_form.html', {
        'student': student
    })


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        return redirect('students:list')

    return render(request, 'students/student_confirm_delete.html', {
        'student': student
    })

def custom_404(request, exception):
    return render(request, '404.html', status=404)