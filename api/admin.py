from django.contrib import admin

from .models import (
    StudentProfile,
    Course,
    Lesson,
    Enrollment
)

admin.site.register(StudentProfile)
admin.site.register(Course)
admin.site.register(Lesson)
admin.site.register(Enrollment)
