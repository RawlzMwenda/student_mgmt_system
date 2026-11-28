
from django.test import TestCase
from django.urls import reverse, resolve
from django.contrib.auth.models import User, Permission
from django.db import IntegrityError, transaction

from .models import Department, Course


class AcademicsModelTests(TestCase):

    def setUp(self):
        self.department = Department.objects.create(
            code='CST',
            name='Computer Science',
            head_of_department='Mr. David'
        )

    def test_create_department(self):
        self.assertEqual(self.department.name, 'Computer Science')

    def test_duplicate_department_code(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Department.objects.create(
                    code='CST',
                    name='Information Technology',
                    head_of_department='Mr. James'
                )

    def test_create_course(self):
        course = Course.objects.create(
            code='TEST101',
            title='Test Course',
            credit_hours=3,
            department=self.department
        )

        self.assertEqual(course.title, 'Test Course')

    def test_duplicate_course_code(self):
        Course.objects.create(
            code='TEST101',
            title='Test Course',
            credit_hours=3,
            department=self.department
        )

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Course.objects.create(
                    code='TEST101',
                    title='Another Course',
                    credit_hours=4,
                    department=self.department
                )


class AcademicsViewTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='academicadmin',
            password='TestPassword123'
        )

        permissions = Permission.objects.filter(
            content_type__app_label='academics'
        )

        self.user.user_permissions.add(*permissions)
        self.client.force_login(self.user)

        self.department = Department.objects.create(
            code='CST',
            name='Computer Science',
            head_of_department='Mr. David'
        )

        self.course = Course.objects.create(
            code='COSC311',
            title='Advanced Web Development',
            credit_hours=3,
            department=self.department
        )

    def test_academics_urls_resolve(self):
        self.assertEqual(
            resolve(reverse('academics:department_list')).url_name,
            'department_list'
        )

        self.assertEqual(
            resolve(reverse('academics:course_list')).url_name,
            'course_list'
        )

    def test_department_list_view(self):
        response = self.client.get(
            reverse('academics:department_list')
        )
        self.assertEqual(response.status_code, 200)

    def test_department_create_view(self):
        response = self.client.post(
            reverse('academics:department_create'),
            {
                'code': 'ICT',
                'name': 'Information Technology',
                'head_of_department': 'Mr. James'
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Department.objects.filter(code='ICT').exists()
        )

    def test_department_update_view(self):
        response = self.client.post(
            reverse(
                'academics:department_update',
                args=[self.department.pk]
            ),
            {
                'code': 'CST',
                'name': 'Updated Computer Science',
                'head_of_department': 'Mr. David'
            }
        )

        self.assertEqual(response.status_code, 302)

        self.department.refresh_from_db()
        self.assertEqual(
            self.department.name,
            'Updated Computer Science'
        )

    def test_course_list_view(self):
        response = self.client.get(
            reverse('academics:course_list')
        )
        self.assertEqual(response.status_code, 200)

    def test_course_create_view(self):
        response = self.client.post(
            reverse('academics:course_create'),
            {
                'code': 'TEST102',
                'title': 'Software Testing',
                'credit_hours': 4,
                'department': self.department.pk
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Course.objects.filter(code='TEST102').exists()
        )

    def test_course_update_view(self):
        response = self.client.post(
            reverse(
                'academics:course_update',
                args=[self.course.pk]
            ),
            {
                'code': 'COSC311',
                'title': 'Updated Web Development',
                'credit_hours': 4,
                'department': self.department.pk
            }
        )

        self.assertEqual(response.status_code, 302)

        self.course.refresh_from_db()
        self.assertEqual(
            self.course.title,
            'Updated Web Development'
        )

    def test_course_delete_view(self):
        response = self.client.post(
            reverse(
                'academics:course_delete',
                args=[self.course.pk]
            )
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            Course.objects.filter(pk=self.course.pk).exists()
        )

    def test_unauthenticated_user_cannot_access_department_list(self):
        self.client.logout()

        response = self.client.get(
            reverse('academics:department_list')
        )

        self.assertEqual(response.status_code, 403)

