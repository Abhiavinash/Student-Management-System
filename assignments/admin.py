from django.contrib import admin
from import_export.admin import ImportExportModelAdmin  # Import the ImportExportModelAdmin class
from .models import Assignment, Submission

@admin.register(Assignment)
class AssignmentAdmin(ImportExportModelAdmin, admin.ModelAdmin):  # Add ImportExportModelAdmin
    list_display = ('title', 'course', 'due_date', 'total_marks', 'is_published', 'created_at')
    list_filter = ('is_published', 'course', 'created_at')
    search_fields = ('title', 'course__title')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Submission)
class SubmissionAdmin(ImportExportModelAdmin, admin.ModelAdmin):  # Add ImportExportModelAdmin
    list_display = ('student', 'assignment', 'status', 'marks_obtained', 'submission_date')
    list_filter = ('status', 'assignment', 'submission_date')
    search_fields = ('student__username', 'assignment__title')
    readonly_fields = ('submission_date',)