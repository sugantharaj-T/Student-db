from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .models import Student
from .forms import StudentForm

from django.core.paginator import Paginator
import csv
from django.http import HttpResponse


@login_required
def student_list(request):

    search = request.GET.get('search')

    students = Student.objects.all()

    if search:
        students = students.filter(
            full_name__icontains=search
        )

    paginator = Paginator(students, 5)

    page_number = request.GET.get('page')

    students = paginator.get_page(page_number)

    return render(
        request,
        'students/student_list.html',
        {'students': students}
    )


@login_required
def add_student(request):

    if request.method == 'POST':

        form = StudentForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            return redirect('student_list')

    else:

        form = StudentForm()

    return render(
        request,
        'students/add_student.html',
        {'form': form}
    )


@login_required
def update_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == 'POST':

        form = StudentForm(
            request.POST,
            request.FILES,
            instance=student
        )

        if form.is_valid():

            form.save()

            return redirect('student_list')

    else:

        form = StudentForm(instance=student)

    return render(
        request,
        'students/update_student.html',
        {'form': form}
    )


@login_required
def delete_student(request, id):

    student = Student.objects.get(id=id)

    student.delete()

    return redirect('student_list')


@login_required
def export_students(request):

    response = HttpResponse(
        content_type='text/csv'
    )

    response['Content-Disposition'] = (
        'attachment; filename=students.csv'
    )

    writer = csv.writer(response)

    writer.writerow([
        'ID',
        'Name',
        'Email',
        'Mobile'
    ])

    students = Student.objects.all()

    for student in students:

        writer.writerow([
            student.id,
            student.full_name,
            student.email,
            student.mobile
        ])

    return response