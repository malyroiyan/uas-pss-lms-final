from django.contrib import admin
from django.urls import path, include

from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView

from api.views import (
    CourseViewSet,
    course_list_html,
    my_courses,
    enroll_page,
    delete_course,
    edit_course,
)

from web import views


router = DefaultRouter()
router.register('courses', CourseViewSet)

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # JWT
    path('api/token/', TokenObtainPairView.as_view(), name="token"),

    # REST API
    path('api/', include(router.urls)),

    # HTML LMS Pages (pakai API Models)
    path("courses/", course_list_html),
    path("my-courses/", my_courses),
    path("enroll/<int:id>/", enroll_page),
    path("courses/delete/<int:id>/", delete_course),
    path("courses/edit/<int:id>/", edit_course),

    # Website pages (Dashboard, Home)
    path("", views.home),
    path("dashboard/", views.dashboard),
    path("logout/", views.logout_view),
]
