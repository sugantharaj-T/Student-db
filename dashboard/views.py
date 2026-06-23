from django.shortcuts import render
from students.models import Student
from courses.models import Course
from marks.models import Marks


def home(request):
    total_students = Student.objects.count()
    total_courses = Course.objects.count()
    total_results = Marks.objects.count()

    recent_results = Marks.objects.all().order_by('-id')[:5]

    grade_points = {
        'O': 10,
        'A+': 9,
        'A': 8,
        'B+': 7,
        'B': 6,
        'C': 5,
        'F': 0
    }

    total_points = 0
    total_credits = 0

    for mark in Marks.objects.all():
        gp = grade_points.get(mark.grade, 0)
        total_points += gp * mark.course.credits
        total_credits += mark.course.credits

    if total_credits > 0:
        gpa = round(total_points / total_credits, 2)
    else:
        gpa = 0

    context = {
        'total_students': total_students,
        'total_courses': total_courses,
        'total_results': total_results,
        'recent_results': recent_results,
        'gpa': gpa,
    }

    return render(request, 'home.html', context)