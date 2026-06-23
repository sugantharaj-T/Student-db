from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .models import Course
from .forms import CourseForm


@login_required
def course_list(request):

    courses = Course.objects.all()

    return render(
        request,
        'courses/course_list.html',
        {'courses': courses}
    )


@login_required
def add_course(request):

    if request.method == 'POST':

        form = CourseForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('course_list')

    else:

        form = CourseForm()

    return render(
        request,
        'courses/add_course.html',
        {'form': form}
    )


@login_required
def update_course(request, id):

    course = Course.objects.get(id=id)

    if request.method == 'POST':

        form = CourseForm(
            request.POST,
            instance=course
        )

        if form.is_valid():

            form.save()

            return redirect('course_list')

    else:

        form = CourseForm(instance=course)

    return render(
        request,
        'courses/update_course.html',
        {'form': form}
    )


@login_required
def delete_course(request, id):

    course = Course.objects.get(id=id)

    course.delete()

    return redirect('course_list')