
from datetime import date

from django.test import TestCase
from django.urls import reverse, resolve
from django.contrib.auth.models import User, Permission
from django.db import IntegrityError, transaction

from .models import Student


class StudentModelTests(TestCase):

    def setUp(self):
        self.student_data = {
            'registration_number': 'TEST001',
            'first_name': 'David',
            'last_name': 'Kamau',
            'email': 'david@test.com',
            'date_of_birth': date(2003, 6, 15),
            'admission_date': date(2026, 1, 10),
        }

    def test_create_student(self):
        student = Student.objects.create(**self.student_data)

        self.assertEqual(student.first_name, 'David')
        self.assertEqual(student.registration_number, 'TEST001')

    def test_duplicate_registration_number(self):
        Student.objects.create(**self.student_data)

        duplicate_data = self.student_data.copy()
        duplicate_data['email'] = 'another@test.com'

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Student.objects.create(**duplicate_data)

    def test_duplicate_email(self):
        Student.objects.create(**self.student_data)

        duplicate_data = self.student_data.copy()
        duplicate_data['registration_number'] = 'TEST002'

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Student.objects.create(**duplicate_data)


class StudentViewTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testadmin',
            password='TestPassword123'
        )

        permissions = Permission.objects.filter(
            content_type__app_label='students',
            codename__in=[
                'view_student',
                'add_student',
                'change_student',
                'delete_student'
            ]
        )

        self.user.user_permissions.add(*permissions)
        self.client.force_login(self.user)

        self.student = Student.objects.create(
            registration_number='TEST003',
            first_name='John',
            last_name='Smith',
            email='john@test.com',
            date_of_birth='2003-05-15',
            admission_date='2026-01-10'
        )

    def test_student_urls_resolve(self):
        self.assertEqual(
            resolve(reverse('students:list')).url_name,
            'list'
        )

        self.assertEqual(
            resolve(reverse('students:create')).url_name,
            'create'
        )

        self.assertEqual(
            resolve(
                reverse('students:detail', args=[self.student.pk])
            ).url_name,
            'detail'
        )

    def test_student_list_view(self):
        response = self.client.get(reverse('students:list'))
        self.assertEqual(response.status_code, 200)

    def test_student_detail_view(self):
        response = self.client.get(
            reverse('students:detail', args=[self.student.pk])
        )
        self.assertEqual(response.status_code, 200)

    def test_student_create_view(self):
        response = self.client.post(
            reverse('students:create'),
            {
                'registration_number': 'TEST004',
                'first_name': 'Mary',
                'last_name': 'Jane',
                'email': 'mary@test.com',
                'date_of_birth': '2002-05-15',
                'admission_date': '2026-01-10',
                'is_active': True
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Student.objects.filter(registration_number='TEST004').exists()
        )

    def test_student_update_view(self):
        response = self.client.post(
            reverse('students:update', args=[self.student.pk]),
            {
                'registration_number': 'TEST003',
                'first_name': 'John',
                'last_name': 'Updated',
                'email': 'john@test.com',
                'date_of_birth': '2003-05-15',
                'admission_date': '2026-01-10',
                'is_active': True
            }
        )

        self.assertEqual(response.status_code, 302)

        self.student.refresh_from_db()
        self.assertEqual(self.student.last_name, 'Updated')

    def test_student_delete_view(self):
        response = self.client.post(
            reverse('students:delete', args=[self.student.pk])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            Student.objects.filter(pk=self.student.pk).exists()
        )

    def test_unauthenticated_user_cannot_access_student_list(self):
        self.client.logout()

        response = self.client.get(reverse('students:list'))

        self.assertEqual(response.status_code, 302)
