from django import forms
from .models import Student
from datetime import date

class StudentForm(forms.ModelForm):
    """Form for creating and updating students"""
    enrollment_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        initial=date.today
    )
    
    class Meta:
        model = Student
        fields = ['name', 'email', 'phone', 'gpa', 'enrollment_date']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter student name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number'
            }),
            'gpa': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter GPA (0.0 - 4.0)',
                'min': '0.0',
                'max': '4.0',
                'step': '0.01'
            }),
            'enrollment_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }
    
    def clean_gpa(self):
        gpa = self.cleaned_data.get('gpa')
        if gpa is not None and (gpa < 0.0 or gpa > 4.0):
            raise forms.ValidationError('GPA must be between 0.0 and 4.0')
        return gpa
