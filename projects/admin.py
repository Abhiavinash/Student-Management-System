from django.contrib import admin
from .models import Project, ProjectReview

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'student', 'status', 'is_featured', 'is_public', 'created_at')
    list_filter = ('status', 'is_featured', 'is_public', 'created_at')
    search_fields = ('title', 'student__username', 'description')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(ProjectReview)
class ProjectReviewAdmin(admin.ModelAdmin):
    list_display = ('project', 'reviewer', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('project__title', 'reviewer__username')
    readonly_fields = ('created_at', 'updated_at')
