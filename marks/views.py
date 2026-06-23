from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .models import Marks
from .forms import MarksForm
from students.models import Student
from courses.models import Course


@login_required
def marks_list(request):

    marks = Marks.objects.all()

    return render(
        request,
        'marks/marks_list.html',
        {'marks': marks}
    )


@login_required
def add_marks(request):

    if request.method == 'POST':

        form = MarksForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('marks_list')

    else:

        form = MarksForm()

    return render(
        request,
        'marks/add_marks.html',
        {'form': form}
    )


@login_required
def update_marks(request, id):

    mark = Marks.objects.get(id=id)

    if request.method == 'POST':

        form = MarksForm(
            request.POST,
            instance=mark
        )

        if form.is_valid():

            form.save()

            return redirect('marks_list')

    else:

        form = MarksForm(instance=mark)

    return render(
        request,
        'marks/update_marks.html',
        {'form': form}
    )


@login_required
def delete_marks(request, id):

    mark = Marks.objects.get(id=id)

    mark.delete()

    return redirect('marks_list')


@login_required
def student_report(request, student_id):

    student = Student.objects.get(
        id=student_id
    )

    marks = Marks.objects.filter(
        student=student
    )

    context = {
        'student': student,
        'marks': marks
    }

    return render(
        request,
        'marks/student_report.html',
        context
    )


@login_required
def course_report(request, course_id):

    course = Course.objects.get(
        id=course_id
    )

    marks = Marks.objects.filter(
        course=course
    )

    context = {
        'course': course,
        'marks': marks
    }

    return render(
        request,
        'marks/course_report.html',
        context
    )