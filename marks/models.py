from django.db import models
from students.models import Student
from courses.models import Course

class Marks(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    internal_marks = models.IntegerField()

    external_marks = models.IntegerField()

    total_marks = models.IntegerField(
        editable=False
    )

    grade = models.CharField(
        max_length=2,
        editable=False
    )

    def save(self, *args, **kwargs):

        self.total_marks = (
            self.internal_marks +
            self.external_marks
        )

        if self.total_marks >= 90:
            self.grade = 'O'

        elif self.total_marks >= 80:
            self.grade = 'A+'

        elif self.total_marks >= 70:
            self.grade = 'A'

        elif self.total_marks >= 60:
            self.grade = 'B+'

        elif self.total_marks >= 50:
            self.grade = 'B'

        elif self.total_marks >= 40:
            self.grade = 'C'

        else:
            self.grade = 'F'

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student} - {self.course}"
    GRADE_POINTS = {
    'O': 10,
    'A+': 9,
    'A': 8,
    'B+': 7,
    'B': 6,
    'C': 5,
    'F': 0
}