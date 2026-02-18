from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
    """Course model"""
    LEVEL_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    course_code = models.CharField(max_length=50, unique=True)
    instructor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='courses_taught')
    
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='beginner')
    category = models.CharField(max_length=100)
    duration_weeks = models.IntegerField(default=4)
    capacity = models.IntegerField(default=50)
    
    cover_image = models.ImageField(upload_to='course_covers/', null=True, blank=True)
    syllabus = models.FileField(upload_to='syllabi/', null=True, blank=True)
    
    start_date = models.DateField()
    end_date = models.DateField()
    
    credits = models.IntegerField(default=3)
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Courses'
        indexes = [
            models.Index(fields=['course_code']),
            models.Index(fields=['instructor']),
        ]

    def __str__(self):
        return f"{self.course_code} - {self.title}"

    def enrollment_count(self):
        return self.enrollments.count()


class Enrollment(models.Model):
    """Student enrollment in course"""
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('dropped', 'Dropped'),
    ]
    
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='course_enrollments')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    enrollment_date = models.DateTimeField(auto_now_add=True)
    completion_date = models.DateField(null=True, blank=True)
    grade = models.CharField(max_length=2, null=True, blank=True, choices=[('A', 'A'), ('B', 'B'), ('C', 'C'), ('D', 'D'), ('F', 'F')])
    
    class Meta:
        unique_together = ('course', 'student')
        ordering = ['-enrollment_date']
    
    def __str__(self):
        return f"{self.student.username} - {self.course.course_code}"


class Lesson(models.Model):
    """Course lesson/module"""
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=200)
    description = models.TextField()
    content = models.TextField()
    order = models.IntegerField(default=0)
    
    video_url = models.URLField(blank=True, null=True)
    resources = models.FileField(upload_to='lesson_resources/', null=True, blank=True)
    
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'created_at']
        verbose_name_plural = 'Lessons'

    def __str__(self):
        return f"{self.course.course_code} - {self.title}"
