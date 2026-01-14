from django.urls import path
from .views import login_page, logout_page, my_courses_page

urlpatterns = [
    path('login/', login_page, name='login'),
    path('logout/', logout_page, name='logout'),
    path('my-courses/', my_courses_page, name='my_courses'),
]
