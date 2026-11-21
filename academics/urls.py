
from django.urls import path
from . import views

app_name = 'academics'

urlpatterns = [
    # Department URLs
    path(
        'departments/',
        views.DepartmentListView.as_view(),
        name='department_list'
    ),
    path(
        'departments/create/',
        views.DepartmentCreateView.as_view(),
        name='department_create'
    ),
    path(
        'departments/<int:pk>/',
        views.DepartmentDetailView.as_view(),
        name='department_detail'
    ),
    path(
        'departments/<int:pk>/update/',
        views.DepartmentUpdateView.as_view(),
        name='department_update'
    ),
    path(
        'departments/<int:pk>/delete/',
        views.DepartmentDeleteView.as_view(),
        name='department_delete'
    ),

    # Course URLs
    path(
        'courses/',
        views.CourseListView.as_view(),
        name='course_list'
    ),
    path(
        'courses/create/',
        views.CourseCreateView.as_view(),
        name='course_create'
    ),
    path(
        'courses/<int:pk>/',
        views.CourseDetailView.as_view(),
        name='course_detail'
    ),
    path(
        'courses/<int:pk>/update/',
        views.CourseUpdateView.as_view(),
        name='course_update'
    ),
    path(
        'courses/<int:pk>/delete/',
        views.CourseDeleteView.as_view(),
        name='course_delete'
    ),
]
