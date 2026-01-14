from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import render, redirect, get_object_or_404

from .models import Course, Enrollment
from .serializers import CourseSerializer


# ===========================
# REST API (dipakai Frontend)
# ===========================
class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all().order_by("-created_at")
    serializer_class = CourseSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title']
    ordering_fields = ['title', 'price', 'created_at']


# ===========================
# HTML PAGES
# ===========================

# List semua course
def course_list_html(request):
    courses = Course.objects.all().order_by("-created_at")
    return render(request, "courses.html", {"courses": courses})


# Enroll ke course
def enroll_page(request, id):
    Enrollment.objects.get_or_create(
        user=request.user,
        course_id=id
    )
    return redirect("/my-courses/")


# Course yang diambil user
def my_courses(request):
    courses = Course.objects.filter(enrollments__user=request.user)
    return render(request, "my_courses.html", {"courses": courses})


# Hapus course
def delete_course(request, id):
    Course.objects.filter(id=id).delete()
    return redirect("/courses/")


# Edit course
def edit_course(request, id):
    course = get_object_or_404(Course, id=id)

    if request.method == "POST":
        course.title = request.POST["title"]
        course.price = request.POST["price"]
        course.description = request.POST["description"]
        course.save()
        return redirect("/courses/")

    return render(request, "edit_course.html", {"course": course})
