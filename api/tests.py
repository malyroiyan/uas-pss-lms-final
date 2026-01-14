
from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from api.models import Course

class CourseTest(APITestCase):
    def setUp(self):
        self.user=User.objects.create_user(username='admin',password='admin123')
        self.client.login(username='admin',password='admin123')
        Course.objects.create(title='Python',description='Belajar',price=100)

    def test_list(self):
        r=self.client.get('/api/courses/')
        self.assertEqual(r.status_code,200)
