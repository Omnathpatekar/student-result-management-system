from django.contrib import admin
from .models import Student, Subject, Result

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'full_name', 'email', 'course', 'year', 'division')
    search_fields = ('student_id', 'full_name', 'email')
    list_filter = ('year', 'course')


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('subject_code', 'subject_name', 'max_marks')
    search_fields = ('subject_code', 'subject_name')


@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'marks_obtained', 'semester')
    list_filter = ('semester', 'subject')
    search_fields = ('student__student_id', 'student__full_name')