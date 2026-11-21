
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)

from .models import Department, Course


# DEPARTMENT VIEWS

class DepartmentListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Department
    template_name = 'academics/department_list.html'
    context_object_name = 'departments'
    permission_required = 'academics.view_department'
    raise_exception = True


class DepartmentDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Department
    template_name = 'academics/department_detail.html'
    context_object_name = 'department'
    permission_required = 'academics.view_department'
    raise_exception = True


class DepartmentCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Department
    fields = ['code', 'name', 'head_of_department']
    template_name = 'academics/department_form.html'
    success_url = reverse_lazy('academics:department_list')
    permission_required = 'academics.add_department'
    raise_exception = True


class DepartmentUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Department
    fields = ['code', 'name', 'head_of_department']
    template_name = 'academics/department_form.html'
    success_url = reverse_lazy('academics:department_list')
    permission_required = 'academics.change_department'
    raise_exception = True


class DepartmentDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Department
    template_name = 'academics/department_confirm_delete.html'
    success_url = reverse_lazy('academics:department_list')
    permission_required = 'academics.delete_department'
    raise_exception = True


# COURSE VIEWS

class CourseListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Course
    template_name = 'academics/course_list.html'
    context_object_name = 'courses'
    permission_required = 'academics.view_course'
    raise_exception = True


class CourseDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Course
    template_name = 'academics/course_detail.html'
    context_object_name = 'course'
    permission_required = 'academics.view_course'
    raise_exception = True


class CourseCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Course
    fields = ['code', 'title', 'credit_hours', 'department']
    template_name = 'academics/course_form.html'
    success_url = reverse_lazy('academics:course_list')
    permission_required = 'academics.add_course'
    raise_exception = True


class CourseUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Course
    fields = ['code', 'title', 'credit_hours', 'department']
    template_name = 'academics/course_form.html'
    success_url = reverse_lazy('academics:course_list')
    permission_required = 'academics.change_course'
    raise_exception = True


class CourseDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Course
    template_name = 'academics/course_confirm_delete.html'
    success_url = reverse_lazy('academics:course_list')
    permission_required = 'academics.delete_course'
    raise_exception = True
