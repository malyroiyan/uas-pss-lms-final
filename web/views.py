from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from api.models import Course, Enrollment
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required


def home(request):
    return render(request, "home.html")


@login_required(login_url='/')
def dashboard(request):
    courses = Course.objects.all().order_by("-id")[:5]
    total_courses = Course.objects.count()
    total_users = User.objects.count()

    context = {
        "courses": courses,
        "total_courses": total_courses,
        "total_users": total_users,
    }

    return render(request, "dashboard.html", context)


@login_required(login_url='/')
def enroll_page(request, id):
    Enrollment.objects.get_or_create(
        user=request.user,
        course_id=id
    )
    return redirect("/my-courses/")


def logout_view(request):
    logout(request)
    return redirect("/")


@login_required(login_url='/')
def my_courses_page(request):
    enrollments = Enrollment.objects.filter(user=request.user)
    return render(request, "my_courses.html", {"enrollments": enrollments})


@login_required(login_url='/')
def course_list(request):
    courses = Course.objects.all()
    return render(request, "course_list.html", {"courses": courses})
