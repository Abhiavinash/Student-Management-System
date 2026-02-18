from django import forms
from .models import Project, ProjectReview

class ProjectForm(forms.ModelForm):
    """Form for creating/updating projects"""
    class Meta:
        model = Project
        fields = ['title', 'description', 'technologies', 'status', 'project_image', 
                  'demo_url', 'github_url', 'start_date', 'end_date', 'is_featured', 'is_public']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Project Title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Describe your project'}),
            'technologies': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Python, Django, React, etc.'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'demo_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://project-demo.com'}),
            'github_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://github.com/username/project'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'project_image': forms.FileInput(attrs={'class': 'form-control'}),
            'is_featured': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_public': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class ProjectReviewForm(forms.ModelForm):
    """Form for project reviews"""
    class Meta:
        model = ProjectReview
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.Select(attrs={'class': 'form-control'}),
            'comment': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Share your feedback...'}),
        }
