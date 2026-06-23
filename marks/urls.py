from django.urls import path
from .views import *

urlpatterns = [

    path('', marks_list, name='marks_list'),

    path('add/', add_marks, name='add_marks'),

    path(
        'update/<int:id>/',
        update_marks,
        name='update_marks'
    ),

    path(
        'delete/<int:id>/',
        delete_marks,
        name='delete_marks'
    ),
    path(
    'report/<int:student_id>/',
    student_report,
    name='student_report'
),
path(
    'course-report/<int:course_id>/',
    course_report,
    name='course_report'
),
]