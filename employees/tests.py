from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from .models import Employee

class EmployeeAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='aryan', password='tests'
        )
        token = self.client.post('/api/token/', {
            'username': 'aryan',
            'password': 'tests'
        }).data['access']

        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

    def test_unauthenticated_access(self):
        self.client.credentials()  # remove token

        response = self.client.get('/api/employee/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    
    def test_create_employee(self):
        response = self.client.post('/api/employee/', {
            'name': 'Harry',
            'email': 'harry@gmail.com',
            'department': 'CEO'
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_duplicate_email(self):
        Employee.objects.create(
            name='Aryan', email='aryantest@gmail.com'
        )
        response = self.client.post('/api/employee/', {
            'name': 'Sunny',
            'email': 'aryantest@gmail.com'
        })
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_get_invalid_employee(self):
        response = self.client.get('/api/employee/70/')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_employee(self):
        emp = Employee.objects.create(
            name='del_test', email='tests123@gmail.com'
        )
        response = self.client.delete(f'/api/employee/{emp.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
