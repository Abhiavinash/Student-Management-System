from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'phone', 'gpa', 'enrollment_date')
    list_filter = ('gpa', 'enrollment_date')
    search_fields = ('name', 'email', 'phone')
    ordering = ('-created_at',)
