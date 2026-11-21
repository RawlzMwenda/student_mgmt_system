
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Student, StudentProfile
from .forms import StudentForm
from academics.models import Department, Course


def home(request):
    total_students = Student.objects.count()
    active_students = Student.objects.filter(is_active=True).count()

    context = {
        'total_students': total_students,
        'active_students': active_students
    }

    return render(request, 'home.html', context)


@login_required
@permission_required('students.view_student', raise_exception=True)
def student_list(request):

    if request.user.groups.filter(name='Student').exists():
        profile = get_object_or_404(
            StudentProfile,
            user=request.user
        )

        students = Student.objects.filter(
            pk=profile.student_id
        )
    else:
        students = Student.objects.all()

    # Search by name or registration number
    search_query = request.GET.get('q', '')

    if search_query:
        students = students.filter(
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(registration_number__icontains=search_query)
        )

    # Filter by department
    department_id = request.GET.get('department', '')

    if department_id:
        students = students.filter(
            department_id=department_id
        )

    # Filter by course
    course_id = request.GET.get('course', '')

    if course_id:
        students = students.filter(
            courses__id=course_id
        )

    students = students.select_related(
        'department'
    ).prefetch_related(
        'courses'
    ).distinct().order_by('first_name')

    # Pagination: 5 students per page
    paginator = Paginator(students, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'students': page_obj,
        'page_obj': page_obj,
        'departments': Department.objects.all(),
        'courses': Course.objects.all(),
        'search_query': search_query,
        'selected_department': department_id,
        'selected_course': course_id
    }

    return render(request, 'students/student_list.html', context)


@login_required
@permission_required('students.add_student', raise_exception=True)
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


@login_required
@permission_required('students.view_student', raise_exception=True)
def student_detail(request, pk):

    student_queryset = Student.objects.select_related(
        'department',
        'profile'
    ).prefetch_related('courses')

    if request.user.groups.filter(name='Student').exists():
        profile = get_object_or_404(
            StudentProfile,
            user=request.user
        )

        student = get_object_or_404(
            student_queryset,
            pk=profile.student_id
        )
    else:
        student = get_object_or_404(
            student_queryset,
            pk=pk
        )

    return render(request, 'students/student_detail.html', {
        'student': student
    })


@login_required
@permission_required('students.change_student', raise_exception=True)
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


@login_required
@permission_required('students.delete_student', raise_exception=True)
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
