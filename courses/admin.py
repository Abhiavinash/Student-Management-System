from django.contrib import admin
from .models import Course, Enrollment, Lesson

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('course_code', 'title', 'instructor', 'level', 'enrollment_count', 'is_active', 'created_at')
    list_filter = ('level', 'is_active', 'category', 'created_at')
    search_fields = ('title', 'course_code', 'instructor__username')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'course_code', 'instructor')
        }),
        ('Course Details', {
            'fields': ('level', 'category', 'duration_weeks', 'capacity', 'credits')
        }),
        ('Media', {
            'fields': ('cover_image', 'syllabus')
        }),
        ('Schedule', {
            'fields': ('start_date', 'end_date')
        }),
        ('Status', {
            'fields': ('is_active', 'created_at', 'updated_at')
        }),
    )


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'status', 'grade', 'enrollment_date')
    list_filter = ('status', 'enrollment_date', 'course')
    search_fields = ('student__username', 'course__title')
    readonly_fields = ('enrollment_date',)


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'order', 'is_published', 'created_at')
    list_filter = ('course', 'is_published', 'created_at')
    search_fields = ('title', 'course__title')
    readonly_fields = ('created_at', 'updated_at')
