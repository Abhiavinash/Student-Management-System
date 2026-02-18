from django.db import models
from django.contrib.auth.models import User
from courses.models import Course

class Assignment(models.Model):
    """Assignment model"""
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='assignments')
    title = models.CharField(max_length=200)
    description = models.TextField()
    instructions = models.TextField()
    
    due_date = models.DateTimeField()
    total_marks = models.IntegerField(default=100)
    
    attachment = models.FileField(upload_to='assignments/', null=True, blank=True)
    is_published = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-due_date']
        verbose_name_plural = 'Assignments'

    def __str__(self):
        return f"{self.course.course_code} - {self.title}"


class Submission(models.Model):
    """Student submission for assignment"""
    STATUS_CHOICES = [
        ('submitted', 'Submitted'),
        ('graded', 'Graded'),
        ('late', 'Late Submission'),
    ]
    
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name='submissions')
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='submissions')
    
    submission_file = models.FileField(upload_to='submissions/')
    submission_date = models.DateTimeField(auto_now_add=True)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='submitted')
    marks_obtained = models.IntegerField(null=True, blank=True)
    feedback = models.TextField(blank=True)
    
    class Meta:
        unique_together = ('assignment', 'student')
        ordering = ['-submission_date']
    
    def __str__(self):
        return f"{self.student.username} - {self.assignment.title}"
    
    def is_late(self):
        return self.submission_date > self.assignment.due_date
